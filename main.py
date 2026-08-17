from datetime import datetime

def normalize_amount(raw_amount: str):
    """
    Cleans OCR amount strings and converts them to floats.
    Returns the float value, or None if the value is missing/invalid.
    """
    if not raw_amount or str(raw_amount).strip() == "" or str(raw_amount).strip().upper() == "N/A":
        return None
        
    clean_str = str(raw_amount).strip().replace('$', '').replace(',', '')
    
    ocr_corrections = {
        'O': '0', 'o': '0',
        'I': '1', 'l': '1', 'i': '1',
        'Z': '2', 'z': '2',
        'S': '5', 's': '5',
        'B': '8'
    }
    
    trans_table = str.maketrans(ocr_corrections)
    clean_str = clean_str.translate(trans_table)
    
    try:
        return float(clean_str)
    except ValueError:
        return None

def normalize_date(raw_date: str):
    """
    Attempts to parse and standardize raw date strings into 'YYYY-MM-DD'.
    Returns the formatted date string, or None if the date is invalid or unparsable.
    """
    if not raw_date or str(raw_date).strip() == "":
        return None
        
    date_str = str(raw_date).strip()
    
    supported_formats = [
        "%Y-%m-%d",  
        "%Y/%m/%d",  
        "%m/%d/%Y",  
        "%b %d, %Y", 
        "%B %d, %Y"  
    ]
    
    for fmt in supported_formats:
        try:
            parsed_date = datetime.strptime(date_str, fmt)
            return parsed_date.strftime("%Y-%m-%d")
        except ValueError:
            continue
            
    return None

def process_records(raw_records: list[dict]) -> tuple[list[dict], list[dict]]:
    """
    Takes the raw records and returns (clean_records, flagged_records).
    Flagged records include a 'reason' field explaining why they were flagged.
    """
    clean_records = []
    flagged_records = []
    
    # Registry to keep track of invoices that have been successfully cleaned
    clean_invoice_ids = set()

    for record in raw_records:
        processed_record = record.copy()
        reasons = []
        
        invoice_id = processed_record.get('invoice_id', '')
        raw_amount = processed_record.get('amount', '')
        raw_date = processed_record.get('date', '')
        vendor = processed_record.get('vendor', '').strip()

        # Amount Checks
        norm_amount = normalize_amount(raw_amount)
        if norm_amount is None:
            reasons.append("Invalid or unparsable amount.")
        elif norm_amount < 0:
            reasons.append("Negative amount is invalid.")
        else:
            processed_record['amount'] = norm_amount

        # Date Checks
        norm_date = normalize_date(raw_date)
        if norm_date is None:
            reasons.append("Invalid or unparsable date.")
        else:
            processed_record['date'] = norm_date
            # Business rule: flag dates older than 2023
            if int(norm_date[:4]) < 2023:
                reasons.append(f"Suspiciously old date ({norm_date}).")

        # Vendor Check
        if not vendor:
            reasons.append("Missing vendor name.")

        # Duplication Check
        if invoice_id in clean_invoice_ids:
            reasons.append(f"Duplicate of already processed clean record: {invoice_id}")
        
        # Output Routing
        if not reasons:
            clean_records.append(processed_record)
            clean_invoice_ids.add(invoice_id)
        else:
            processed_record['reason'] = " | ".join(reasons)
            flagged_records.append(processed_record)

    return clean_records, flagged_records

# --- Test Execution ---
if __name__ == "__main__":
    raw_records = [
        {"invoice_id": "INV-1001", "amount": "$1,200.00", "date": "2024-01-05", "vendor": "Acme Corp"},
        {"invoice_id": "INV-1002", "amount": "95O.5", "date": "01/06/2024", "vendor": "Beta LLC"},
        {"invoice_id": "INV-1003", "amount": "N/A", "date": "2024-01-07", "vendor": "Acme Corp"},
        {"invoice_id": "INV-1004", "amount": "2,340", "date": "Jan 8, 2024", "vendor": ""},
        {"invoice_id": "INV-1001", "amount": "$1,200.00", "date": "2024-01-05", "vendor": "Acme Corp"},
        {"invoice_id": "INV-1005", "amount": "-450.00", "date": "2024-13-40", "vendor": "Gamma Inc"},
        {"invoice_id": "INV-1006", "amount": " ", "date": "2024/01/09", "vendor": "Delta Co"},
        {"invoice_id": "INV-1007", "amount": "3200.00", "date": "2019-01-10", "vendor": "Acme Corp"},
    ]

    clean, flagged = process_records(raw_records)
    
    print(f"--- Clean Records ({len(clean)}) ---")
    for r in clean: print(r)
        
    print(f"\n--- Flagged Records ({len(flagged)}) ---")
    for r in flagged: print(r)