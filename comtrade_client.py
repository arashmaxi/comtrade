import comtradeapicall

subscription_key = "YOUR_SUBSCRIPTION_KEY"


async def fetch_comtrade_data(hs, reporter, partner, year):
    """
    دریافت داده از Comtrade به صورت async
    """
    df = comtradeapicall.getFinalData(
        subscription_key,
        typeCode="C",
        freqCode="A",
        clCode="HS",
        period=str(year),
        reporterCode=reporter,
        cmdCode=hs,
        flowCode="M",
        partnerCode=partner,
        partner2Code=None,
        customsCode=None,
        motCode=None,
        maxRecords=5000,
        format_output="JSON",
        breakdownMode="classic",
        includeDesc=True,
    )
    return df
