# extract

## naive
Based on the information provided in the email, here are the key details:

- **Subject:** Payment reminder
- **Email Sender:** Arjun Nair, Brightleaf Supplies
- **Recipient:** Meera
- **Invoice Information:**
  - Invoice Number: INV-2047
  - Amount: Rs 48,500
  - Due Date: 13 November 2026
  - Status: Unpaid as of the date of the email
- **Reference Invoice Information:**
  - Invoice Number: INV-1998
  - Amount: Rs 12,000
  - Payment Date: 2 November 2026
- **Payment Deadline:** By Friday, 4 December 2026
- **Contact for Questions:** accounts@brightleaf.example

This email is a reminder to pay the outstanding invoice and includes the necessary contact information for further questions.

## improved
```json
{
  "invoice_number": "INV-2047",
  "amount": 48500,
  "currency": "Rs",
  "due_date": "2026-11-13",
  "pay_by": "2026-12-04",
  "contact_email": "accounts@brightleaf.example",
  "sender": "Arjun Nair",
  "company": "Brightleaf Supplies"
}
```
