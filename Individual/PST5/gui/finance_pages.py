# gui/finance_pages.py
import streamlit as st
import pandas as pd

def show_finance_page(manager):
    """Renders the UI for all financial operations."""
    st.header("💰 Finance & Payments")

    # --- Section 1: Record a Payment ---
    st.subheader("💳 Record New Payment")
    with st.form("payment_form"):
        # Create a selectbox to choose a student
        if manager.students:
            student_list = {f"{s.name} (ID: {s.id})": s.id for s in manager.students}
            selected_student_name = st.selectbox("Select Student", student_list.keys())
            
            # Create a number_input for amount and a text_input for method
            amount = st.number_input("Payment Amount ($)", min_value=0.01, step=0.01, format="%.2f")
            method = st.selectbox("Payment Method", ["Credit Card", "Cash", "Bank Transfer", "Debit Card", "Other"])
            
            # If "Other" is selected, allow custom input
            if method == "Other":
                method = st.text_input("Enter Payment Method")
            
            submitted = st.form_submit_button("Record Payment")
            if submitted:
                student_id = student_list[selected_student_name]
                
                # Validate inputs
                if amount <= 0:
                    st.error("❌ Payment amount must be greater than 0")
                elif not method or method == "Other":
                    st.error("❌ Please enter a valid payment method")
                else:
                    # Call manager.record_payment() and show a success message
                    success = manager.record_payment(student_id, amount, method)
                    if success:
                        st.success(f"✅ Payment of ${amount:.2f} for {selected_student_name.split(' (ID:')[0]} recorded successfully!")
                        st.balloons()
                    else:
                        st.error("❌ Failed to record payment. Please try again.")
        else:
            st.warning("⚠️ No students available. Please add students first.")

    st.divider()

    # --- Section 2: View Payment History ---
    st.subheader("📊 View Student Payment History")
    
    if manager.students:
        student_list = {f"{s.name} (ID: {s.id})": s.id for s in manager.students}
        history_student_name = st.selectbox("Select Student to View History", student_list.keys(), key="history_student")
        
        if st.button("View Payment History"):
            history_student_id = student_list[history_student_name]
            # Call manager.get_payment_history()
            history = manager.get_payment_history(history_student_id)
            
            if history:
                # Convert the list of dictionaries to a pandas DataFrame and display it
                df = pd.DataFrame(history)
                
                # Format the DataFrame
                if 'timestamp' in df.columns:
                    df['timestamp'] = pd.to_datetime(df['timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')
                
                # Reorder columns for better display
                column_order = ['student_name', 'amount', 'method', 'timestamp']
                df = df[[col for col in column_order if col in df.columns]]
                
                # Rename columns for better readability
                df.columns = ['Student Name', 'Amount ($)', 'Payment Method', 'Date & Time']
                
                st.dataframe(df, use_container_width=True)
                
                # Show summary statistics
                total_paid = sum([record['amount'] for record in history])
                st.success(f"💵 Total Payments: ${total_paid:.2f}")
                st.info(f"📝 Number of Transactions: {len(history)}")
            else:
                st.info(f"ℹ️ {history_student_name.split(' (ID:')[0]} has no payment history.")
    else:
        st.warning("⚠️ No students available.")

    st.divider()

    # --- Section 3: All Payments Overview ---
    st.subheader("📈 All Payments Overview")
    
    if manager.finance_log:
        # Display all finance records
        all_payments_df = pd.DataFrame(manager.finance_log)
        
        # Format timestamp
        if 'timestamp' in all_payments_df.columns:
            all_payments_df['timestamp'] = pd.to_datetime(all_payments_df['timestamp']).dt.strftime('%Y-%m-%d %H:%M:%S')
        
        # Reorder and rename columns
        column_order = ['student_name', 'amount', 'method', 'timestamp']
        all_payments_df = all_payments_df[[col for col in column_order if col in all_payments_df.columns]]
        all_payments_df.columns = ['Student Name', 'Amount ($)', 'Payment Method', 'Date & Time']
        
        # Sort by timestamp (most recent first)
        all_payments_df = all_payments_df.sort_values('Date & Time', ascending=False)
        
        st.dataframe(all_payments_df, use_container_width=True)
        
        # Summary statistics
        col1, col2, col3 = st.columns(3)
        
        with col1:
            total_revenue = sum([record['amount'] for record in manager.finance_log])
            st.metric("Total Revenue", f"${total_revenue:.2f}")
        
        with col2:
            total_transactions = len(manager.finance_log)
            st.metric("Total Transactions", total_transactions)
        
        with col3:
            if total_transactions > 0:
                avg_payment = total_revenue / total_transactions
                st.metric("Average Payment", f"${avg_payment:.2f}")
        
        # Payment method breakdown
        st.write("**Payment Methods Breakdown:**")
        payment_methods = {}
        for record in manager.finance_log:
            method = record['method']
            payment_methods[method] = payment_methods.get(method, 0) + 1
        
        for method, count in payment_methods.items():
            st.write(f"- {method}: {count} transaction(s)")
        
    else:
        st.info("ℹ️ No payment records available yet.")

    st.divider()

    # --- Section 4: Export Finance Report ---
    st.subheader("📥 Export Finance Report")
    
    col1, col2 = st.columns(2)
    
    with col1:
        filename = st.text_input("Report Filename", value="finance_report.csv")
    
    with col2:
        st.write("")  # Spacer
        st.write("")  # Spacer
        if st.button("Export Finance Report", type="primary"):
            if filename:
                out_path = f"reports/{filename}"
                success = manager.export_report("finance", out_path)
                if success:
                    st.success(f"✅ Finance report exported to {out_path}")
                else:
                    st.error("❌ Failed to export report")
            else:
                st.warning("⚠️ Please enter a filename")