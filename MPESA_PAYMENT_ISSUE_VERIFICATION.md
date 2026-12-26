# M-Pesa payment issue verification

## Student flow

The payment issue form records the student's email, KCSE index, selected course category, M-Pesa receipt, Paybill account/reference, and screenshot. The screenshot is kept in Cloudinary and the issue details are written to MongoDB `payment_issues`.

The app first checks its own confirmed payment records. If the receipt, email, index, category, and account reference agree, it resolves the issue from those records. Otherwise it submits a Daraja Transaction Status query. The callback only activates access when Safaricom returns the exact receipt and Paybill account reference, and the account reference also matches the submitted KCSE index. The activation is restricted to the category on the issue. The student receives a no-charge retry email with the correct checker link.

An explicit Safaricom no-match or reference mismatch is recorded as `rejected` and emailed. A timeout, credentials problem, API error, or incomplete response stays pending for review and is never treated as proof of fraud or as grounds to activate.

## Safaricom and Render configuration

The existing app needs the following Daraja Transaction Status configuration in Render. Do not put real secrets in Git or `.env.example`.

| Variable | Value |
| --- | --- |
| `MPESA_TRANSACTION_STATUS_INITIATOR` | The API Initiator configured for the live Paybill |
| `MPESA_TRANSACTION_STATUS_SECURITY_CREDENTIAL` | The encrypted Initiator credential generated with Safaricom's production certificate; this is not the STK Passkey |
| `MPESA_TRANSACTION_STATUS_IDENTIFIER_TYPE` | `4` for a Paybill shortcode |
| `MPESA_TRANSACTION_STATUS_RESULT_URL` | `https://www.studentsplacement.co.ke/mpesa/payment-issues/status-result` |
| `MPESA_TRANSACTION_STATUS_TIMEOUT_URL` | `https://www.studentsplacement.co.ke/mpesa/payment-issues/status-timeout` |

The existing production `MPESA_CONSUMER_KEY`, `MPESA_CONSUMER_SECRET`, and `MPESA_SHORTCODE` are also used. Safaricom must grant/enable Transaction Status access for the live shortcode and Initiator. A successful HTTP acknowledgement only means Safaricom accepted the asynchronous query; the app waits for the result callback before deciding.

### Generate the SecurityCredential locally

1. Sign in to the Safaricom Daraja portal and open **Docs** for the **Production** environment. Download Safaricom's production public certificate (`.cer` or `.pem`). Do not use a sandbox certificate for the live shortcode.
2. In the project directory, with the Python virtual environment active, run this in PowerShell (replace the path with where you saved the certificate):

   ```powershell
   python scripts/generate_mpesa_security_credential.py "C:\Users\ADMIN\Downloads\production_certificate.cer"
   ```

3. At the prompt, enter the password for the M-Pesa **API operator** (the operator with Transaction Status query permission). Input is hidden. This is not your Daraja website login password, Consumer Secret, or STK Passkey.
4. Copy the generated base64 value into Render as `MPESA_TRANSACTION_STATUS_SECURITY_CREDENTIAL`. Set `MPESA_TRANSACTION_STATUS_INITIATOR` to the exact API operator username, `kuccps` in this setup.

The helper encrypts the password with Safaricom's certificate using RSA PKCS#1 v1.5 and base64-encodes the result. It prints only the encrypted value and does not save the password or credential to a file. Keep the certificate and generated credential out of Git. If Safaricom resets the API operator password, generate a new credential with the matching Production certificate and update Render.

## Admin log

`/admin/payment-issues/all` is the admin-only log. It lists submitted reports and filters approved, rejected, deleted, and pending records. A stale or unavailable query can be retried there. The normal `/admin/payment-issues` screen remains the pending queue.

## Safaricom references

- [Daraja Transaction Status API](https://developer.safaricom.co.ke/apis/TransactionStatus)
- [Daraja Customer to Business API](https://developer.safaricom.co.ke/apis/CustomerToBusiness)
- [Safaricom Daraja developer portal](https://developer.safaricom.co.ke/)
