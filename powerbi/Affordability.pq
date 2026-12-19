let
    Source = Csv.Document(File.Contents(CsvPath), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {
        {"geo", type text}, {"year", Int64.Type}, {"weekly_rent_nzd", type number},
        {"annual_income_nzd", type number}, {"rent_income_ratio", Percentage.Type}
    }, "en-NZ")
in
    Types
