args <- commandArgs(trailingOnly = TRUE)
stopifnot(length(args) == 1L)
data <- read.csv(file.path(args[1], "affordability.csv"), encoding = "UTF-8")
stopifnot(nrow(data) > 0L, !anyDuplicated(data[c("geo", "year")]),
          all(data$weekly_rent_nzd > 0), all(data$annual_income_nzd > 0),
          all(abs(data$rent_income_ratio -
                  52 * data$weekly_rent_nzd / data$annual_income_nzd) < 1e-10))

changes <- lapply(split(data, data$geo), function(series) {
  series <- series[order(series$year), ]
  transform(series, change_pp = c(NA_real_, 100 * diff(rent_income_ratio)),
            prior_year = c(NA_integer_, head(year, -1L)))
})
write.csv(do.call(rbind, changes), file.path(args[1], "changes.csv"), row.names = FALSE)

national <- subset(data, geo == "NZ")
national <- national[order(national$year), ]
latest <- subset(data, year == max(year))
latest <- latest[order(latest$rent_income_ratio), ]
if (nrow(national) > 0L) {
  svg(file.path(args[1], "preview.svg"), width = 11, height = 4.5, bg = "#F6F9FA")
  par(mfrow = c(1, 2), mar = c(4.5, 5.5, 4, 1.5), fg = "#183347", col.axis = "#183347")
  plot(national$year, 100 * national$rent_income_ratio, type = "b",
       col = "#007B74", lwd = 2, pch = 19, ylim = c(0, 30), xaxt = "n",
       xlab = "Census year", ylab = "Rent to income ratio (%)", main = "New Zealand")
  axis(1, at = national$year)
  barplot(100 * latest$rent_income_ratio, names.arg = latest$geo, horiz = TRUE,
          las = 1, col = "#007B74", border = NA, xlim = c(0, 30),
          xlab = "Rent to income ratio (%)", main = paste("Census comparison", max(data$year)))
  dev.off()
}
