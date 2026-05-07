import re
import base64

def extract_contact(text):
    """To find email from Text."""
    emails = re.findall(r'[a-z0-9\.\-+_]+@[a-z0-9\.\-+_]+\.[a-z]+', text.lower())
    return emails[0] if emails else "Contact not found"

def generate_csv_link(df):
    """To make download link of Dataframe."""
    csv = df.to_csv(index=False)
    b64 = base64.b64encode(csv.encode()).decode()
    return f'<a href="data:file/csv;base64,{b64}" download="Zenith_Report.csv" style="text-decoration:none; background:#238636; color:white; padding:10px 20px; border-radius:8px; font-weight:bold;">📥 Download Full Report</a>'