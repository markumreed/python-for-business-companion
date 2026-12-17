"""Write one small group to a file for a spreadsheet check, and print Python's total."""

from pathlib import Path

from sales_lines import sales_lines

lines = sales_lines()
group = lines[(lines["store_id"] == "S08") & (lines["category"] == "Storage")
              & lines["transaction_date"].str.startswith("2026-09")]  # fmt: skip
extract = group[["line_id", "quantity", "unit_price", "discount_amount"]].copy()
extract["kept"] = (~group["returned"]).astype(int)  # 1 if kept, 0 if returned
Path("output").mkdir(exist_ok=True)
extract.to_csv("output/s08_storage_2026_09.csv", index=False)

print(f"Lines written: {len(extract)} (returned: {(extract['kept'] == 0).sum()})")
print(f"Python's net sales for the group: ${group['net_sales'].sum():,.2f}")
