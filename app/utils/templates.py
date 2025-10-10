# create templates using mjml
def verify_email_template(verify_link: str):
    return f"""
    <html>
      <body style='font-family: Arial, sans-serif; background-color: #f9f9f9; padding: 20px;'>
        <div style='max-width: 500px; margin: auto; background: #fff; border-radius: 8px; box-shadow: 0 2px 8px #eee; padding: 30px;'>
          <h2 style='color: #d9534f;'>Verify Email</h2>
          <p>WYou registered on rootshq. Click the button below to verify your email:</p>
          <a href='{verify_link}' style='display: inline-block; padding: 12px 24px; background: #d9534f; color: #fff; border-radius: 5px; text-decoration: none; font-weight: bold;'>Verify email</a>
          <p style='margin-top: 20px;'>Or copy and paste this link into your browser:<br><a href='{verify_link}'>{verify_link}</a></p>
          <p style='color: #888; font-size: 12px; margin-top: 30px;'>If you did not request a password reset, you can safely ignore this email.</p>
          <p style='margin-top: 20px;'>Best regards,<br>The Roots Team</p>
        </div>
      </body>
    </html>
    """
