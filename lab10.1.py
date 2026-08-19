def price_engine(asset_costs):
    
    asset_costs.sort(reverse=True)

   
    print("Top 3 priciest assets:")
    for price in asset_costs[:3]:
        print(price)


assets = [250.5, 1200.75, 450.25, 999.99, 750.5]

price_engine(assets)