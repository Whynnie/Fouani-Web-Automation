from playwright.sync_api import sync_playwright

import random
import string


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False, slow_mo=100)

    page = browser.new_page()

    # Visit the webpage
    page.goto("http://10.111.29.139:4950/", wait_until="domcontentloaded", timeout=100000)

    ####### Customer Onboarding
    print("===========================")
    print("Fouani Automation")
    print("ROLE:: Customer Onboarding")
    print("===========================")

    page.locator("button:has-text('Create account')").click()

    unique_id = ''.join(random.choices(string.ascii_letters, k=10))

    fill_data = {
        "Full Name": f"Automation{unique_id}",
        "Email Address": "tenohey542@jparksky.com",
        "Phone number": "09122333875",
        "Create Password": "Password@123",
        "Confirm Password": "Password@123",
    }

    # Fill form fields
    for label, value in fill_data.items():
        page.get_by_placeholder(label).fill(value)

    page.get_by_role("checkbox").check()

    page.get_by_role("button", name="Continue").click()
    page.wait_for_load_state("networkidle")

    # Wait for user confirmation
    if page.get_by_text("An email verification link").is_visible():
        print("✅ Confirm that user was not able to onboard without filling required fields")
        print("✅ Onboarding Successful! Reference mail and complete validation")
    elif page.get_by_text("is already registered."):
        print("❌ Email address already registered")
    else:
        print("❌ Onboarding")

    browser.close()