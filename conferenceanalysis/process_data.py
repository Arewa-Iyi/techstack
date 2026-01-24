import pandas as pd
import re

def clean_phone_number(phone):
    if isinstance(phone, str):
        # 1. Remove extension first (e.g., x1234 or ext.123)
        phone_no_ext = re.sub(r'[xX](ext\.)?\d+', '', phone)

        # 2. Remove all non-digit characters from the remaining string
        digits = re.sub(r'[^0-9]', '', phone_no_ext)

        # 3. Handle country codes and length
        if len(digits) > 10 and digits.startswith('1'):
            # If it starts with '1' and is more than 10 digits, assume it's already got the country code, take the last 10 digits
            digits = digits[-10:]
        elif len(digits) > 10 and digits.startswith('001'):
            # If it starts with '001', remove it and take the last 10 digits
            digits = digits[3:][-10:]
        elif len(digits) == 10:
            # Already a 10-digit number
            pass
        else:
            return f'UNPARSED: {phone}' # Keep original if it doesn't fit a 10-digit US number after cleaning

        # 4. Format to +1-XXX-XXX-XXXX (assuming US numbers)
        return f'+1-{digits[0:3]}-{digits[3:6]}-{digits[6:10]}'
    return None

def process_attendee_data(input_csv, output_csv):
    df = pd.read_csv(input_csv)

    # 1. Clean Phone Numbers
    df['Phone'] = df['Phone'].apply(clean_phone_number)

    # 2. Create Full Name
    df['Full Name'] = df['First Name'] + ' ' + df['Last Name']

    # 3. Standardize Company and Title capitalization
    df['Company'] = df['Company'].str.title()
    df['Title'] = df['Title'].str.title()


    # 4. Reorder and select relevant columns for CRM import
    crm_df = df[[
        'Attendee ID',
        'Full Name',
        'First Name',
        'Last Name',
        'Email',
        'Company',
        'Title',
        'Phone',
        'Address',
        'City',
        'State',
        'Postal Code',
        'County',
        'Events Attended',
        'Lead Score'
    ]]

    # 5. Save to new CSV
    crm_df.to_csv(output_csv, index=False)
    print(f"Cleaned data saved to {output_csv}")

if __name__ == "__main__":
    input_file = 'techstack2025_attendee_scans.csv'
    output_file = 'crm_import_ready.csv'
    process_attendee_data(input_file, output_file)
