"""
Service Renewals Analyzer - Streamlit Web App
Upload your Excel file and get instant quarterly renewal summaries.
"""

import streamlit as st
import pandas as pd
from io import BytesIO
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

st.set_page_config(
    page_title="Service Renewals Analyzer",
    page_icon="📊",
    layout="wide"
)

def analyze_renewals(df, year, sheet_name=None):
    """Analyze renewal data and generate quarterly summary."""
    # Convert End Date to datetime
    df['End Date'] = pd.to_datetime(df['End Date'], errors='coerce')
    
    # Filter for specified year
    df['Year'] = df['End Date'].dt.year
    df_filtered = df[df['Year'] == year].copy()
    
    # Extract quarter
    df_filtered['Quarter'] = df_filtered['End Date'].dt.to_period('Q')
    
    # Group by Quarter and Renewed status
    summary = df_filtered.groupby(['Quarter', 'Renewed']).size().unstack(fill_value=0)
    
    return summary, df_filtered

def create_summary_dataframe(summary):
    """Convert summary pivot table to formatted DataFrame."""
    export_data = []
    
    for quarter in summary.index:
        row = {
            'Quarter': str(quarter),
            'Pending': int(summary.loc[quarter, 'Pending']) if 'Pending' in summary.columns else 0,
            'Renewed': int(summary.loc[quarter, 'Renewed']) if 'Renewed' in summary.columns else 0,
            'Decline Coverage': int(summary.loc[quarter, 'Decline Coverage']) if 'Decline Coverage' in summary.columns else 0,
            'Deinstalled': int(summary.loc[quarter, 'Deinstalled']) if 'Deinstalled' in summary.columns else 0,
        }
        row['Total'] = row['Pending'] + row['Renewed'] + row['Decline Coverage'] + row['Deinstalled']
        export_data.append(row)
    
    # Add totals row
    totals = {
        'Quarter': 'TOTAL',
        'Pending': sum(row['Pending'] for row in export_data),
        'Renewed': sum(row['Renewed'] for row in export_data),
        'Decline Coverage': sum(row['Decline Coverage'] for row in export_data),
        'Deinstalled': sum(row['Deinstalled'] for row in export_data),
    }
    totals['Total'] = totals['Pending'] + totals['Renewed'] + totals['Decline Coverage'] + totals['Deinstalled']
    export_data.append(totals)
    
    return pd.DataFrame(export_data)

def create_excel_download(summary_df, year):
    """Create formatted Excel file for download."""
    output = BytesIO()
    
    # Write to Excel
    summary_df.to_excel(output, index=False, sheet_name='Summary', engine='openpyxl')
    
    # Load workbook for formatting
    output.seek(0)
    wb = load_workbook(output)
    ws = wb.active
    
    # Define styles
    header_fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
    header_font = Font(color='FFFFFF', bold=True, size=11)
    total_fill = PatternFill(start_color='D9E1F2', end_color='D9E1F2', fill_type='solid')
    total_font = Font(bold=True, size=11)
    border = Border(
        left=Side(style='thin'),
        right=Side(style='thin'),
        top=Side(style='thin'),
        bottom=Side(style='thin')
    )
    center_align = Alignment(horizontal='center', vertical='center')
    
    # Format header row
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = center_align
        cell.border = border
    
    # Format data rows
    for row in range(2, ws.max_row + 1):
        for col in range(1, ws.max_column + 1):
            cell = ws.cell(row=row, column=col)
            cell.border = border
            cell.alignment = center_align
            
            # Format totals row
            if cell.row == ws.max_row:
                cell.fill = total_fill
                cell.font = total_font
    
    # Adjust column widths
    ws.column_dimensions['A'].width = 12
    ws.column_dimensions['B'].width = 12
    ws.column_dimensions['C'].width = 12
    ws.column_dimensions['D'].width = 18
    ws.column_dimensions['E'].width = 14
    ws.column_dimensions['F'].width = 10
    
    # Save to BytesIO
    output = BytesIO()
    wb.save(output)
    output.seek(0)
    
    return output

# Streamlit App UI
st.title("📊 Service Renewals Analyzer")
st.markdown("Upload your service renewals Excel file to generate quarterly summaries.")

# Sidebar for settings
with st.sidebar:
    st.header("Settings")
    year = st.number_input("Year to Analyze", min_value=2020, max_value=2030, value=2025, step=1)
    st.markdown("---")
    st.markdown("### About")
    st.markdown("This tool analyzes service renewal data and provides quarterly breakdowns.")
    st.markdown("**Categories:**")
    st.markdown("- **Pending**: Items awaiting renewal")
    st.markdown("- **Renewed**: Successfully renewed")
    st.markdown("- **Decline Coverage**: Coverage declined")
    st.markdown("- **Deinstalled**: Deinstalled items")

# File upload
uploaded_file = st.file_uploader("Upload Excel File", type=['xlsx', 'xls'])

if uploaded_file is not None:
    try:
        # Load Excel file
        excel_file = pd.ExcelFile(uploaded_file)
        
        # Let user select sheet
        sheet_names = excel_file.sheet_names
        selected_sheet = st.selectbox("Select Sheet", sheet_names)
        
        # Load data
        df = pd.read_excel(uploaded_file, sheet_name=selected_sheet)
        
        # Check if required columns exist
        if 'End Date' not in df.columns or 'Renewed' not in df.columns:
            st.error("❌ Required columns not found! Please ensure your file has 'End Date' and 'Renewed' columns.")
        else:
            # Analyze data
            summary, df_filtered = analyze_renewals(df, year, selected_sheet)
            
            if len(df_filtered) == 0:
                st.warning(f"⚠️ No records found for year {year}")
            else:
                st.success(f"✅ Found {len(df_filtered)} records for year {year}")
                
                # Create summary DataFrame
                summary_df = create_summary_dataframe(summary)
                
                # Display summary table
                st.subheader(f"{year} Service Renewals Summary")
                
                # Style the dataframe
                def highlight_total(row):
                    if row['Quarter'] == 'TOTAL':
                        return ['background-color: #D9E1F2; font-weight: bold'] * len(row)
                    return [''] * len(row)
                
                styled_df = summary_df.style.apply(highlight_total, axis=1)
                st.dataframe(styled_df, use_container_width=True, hide_index=True)
                
                # Create two columns for metrics
                col1, col2, col3, col4 = st.columns(4)
                
                totals = summary_df[summary_df['Quarter'] == 'TOTAL'].iloc[0]
                
                with col1:
                    st.metric("Pending", totals['Pending'])
                with col2:
                    st.metric("Renewed", totals['Renewed'])
                with col3:
                    st.metric("Decline Coverage", totals['Decline Coverage'])
                with col4:
                    st.metric("Deinstalled", totals['Deinstalled'])
                
                # Visualization
                st.subheader("Quarterly Breakdown")
                
                # Prepare data for chart (exclude TOTAL row)
                chart_data = summary_df[summary_df['Quarter'] != 'TOTAL'].copy()
                chart_data = chart_data.set_index('Quarter')[['Pending', 'Renewed', 'Decline Coverage', 'Deinstalled']]
                
                st.bar_chart(chart_data)
                
                # Download button
                st.subheader("Download Report")
                excel_data = create_excel_download(summary_df, year)
                
                st.download_button(
                    label="📥 Download Excel Report",
                    data=excel_data,
                    file_name=f"renewal_summary_{year}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )
                
                # Show detailed breakdown
                with st.expander("View Detailed Status Breakdown"):
                    status_counts = df_filtered['Renewed'].value_counts()
                    st.write(status_counts)
                
    except Exception as e:
        st.error(f"❌ Error processing file: {str(e)}")
        st.exception(e)
else:
    # Show instructions when no file is uploaded
    st.info("👆 Please upload an Excel file to begin analysis.")
    
    st.markdown("### Expected File Format")
    st.markdown("""
    Your Excel file should contain at least these columns:
    - **End Date**: Date field (used to determine quarters)
    - **Renewed**: Status field with values like:
        - Pending
        - Renewed
        - Decline Coverage
        - Deinstalled
    """)
    
    # Show sample data
    st.markdown("### Sample Data Preview")
    sample_data = pd.DataFrame({
        'Account Name': ['Company A', 'Company B', 'Company C'],
        'End Date': ['2025-01-15', '2025-03-20', '2025-06-10'],
        'Renewed': ['Renewed', 'Pending', 'Decline Coverage']
    })
    st.dataframe(sample_data, use_container_width=True)
