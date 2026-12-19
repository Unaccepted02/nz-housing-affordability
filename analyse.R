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
