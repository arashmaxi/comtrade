import comtradeapicall
import pandas as pd

# ====== USER SETTINGS ======
subscription_key = "YOUR_API_KEY"
output_file = "Spain_HS27_Imports_2022_2025.xlsx"

# Parameters
reporter = "724"  # Spain
cmd = "2713"  # HS code 27
flow = "M"  # Imports
years = [2022]

all_data = []

for year in years:
    print(f"Downloading data for {year}...")

    df = comtradeapicall.getFinalData(
        subscription_key,
        typeCode="C",
        freqCode="A",
        clCode="HS",
        period=str(year),
        reporterCode=reporter,
        cmdCode=cmd,
        flowCode=flow,
        partnerCode=None,
        # ---- THESE WERE MISSING ----
        partner2Code=None,
        customsCode=None,
        motCode=None,
        # ---------------------------
        maxRecords=250000,
        format_output="JSON",
        aggregateBy=None,
        breakdownMode="classic",
        countOnly=None,
        includeDesc=True,
    )

    if df is not None and not df.empty:
        df["Year"] = year
        all_data.append(df)

if all_data:
    final_df = pd.concat(all_data, ignore_index=True)

    columns_to_keep = [
        "Year",
        "reporterDesc",
        "partnerDesc",
        "cmdCode",
        "cmdDesc",
        "flowDesc",
        "primaryValue",
    ]

    final_df = final_df[columns_to_keep]

    final_df.to_excel(output_file, index=False)

    print("Data successfully saved to:", output_file)

else:
    print("No data returned from API.")
