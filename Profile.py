
from playwright.sync_api import sync_playwright
import re
import time

import random
import string



with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False, slow_mo=900)

    page = browser.new_page()

    # Visit the webpage
    page.goto("http://10.111.29.139:4950/", wait_until="domcontentloaded", timeout=100000)

    ####### Customer Onboarding
    print("========================")
    print("Fouani Automation")
    print("ROLE:: Card Application")
    print("========================")
    
    page.get_by_role("button", name="Login").click()

    email = "tenohey542@jparksky.com"
    page.locator("input[name=\"email\"]").fill(email)
    page.locator("input[name=\"password\"]").fill("Password@123")
    page.get_by_role("button", name="Login").click()
    page.wait_for_load_state("networkidle")

    page.get_by_role("button", name="Update Profile").click()
    page.wait_for_load_state()

    # view page
    if page.get_by_role("heading", name="Update Profile").is_visible():
        print("== Updating Profile ==")
    else:
        print("")

    # Generate 9 random digits
    unique_id = ''.join(random.choices(string.ascii_letters, k=4))
    name = f"Auto{unique_id}"
    numb = "090" + ''.join(random.choices(string.digits, k=8))

    page.locator("input[name=\"fullName\"]").fill(name)
    page.locator("input[name=\"phoneNo\"]").fill(numb)
    page.wait_for_load_state()
    page.get_by_role("button", name="Update Profile").click()
    page.wait_for_load_state(timeout= 10000)

#     # View success update response message
    if page.get_by_text("Successfully updated user").is_visible():
        print("✅ Profile changed!")
    else:
        print("❌ Profile changed")
    page.wait_for_timeout(timeout= 5000)

    #Confirm update
    if page.get_by_text(f"{name}", exact=True).is_visible() and page.get_by_text(f"{numb}", exact=True).is_visible():
        print("✅ Profile updated!")
    else:
        print("❌ Profile Update")    #### DONE

    # # Change password #..........................#### DONE

    # old_pass = "Password@123"
    # new_pass = "Password@1233"
    # page.get_by_role("button", name="Change Password").click()
    # page.locator("input[name=\"oldPassword\"]").fill(old_pass)
    # page.locator("input[name=\"newPassword\"]").fill(new_pass)
    # page.locator("input[name=\"confirmPassword\"]").fill(new_pass)
    # page.wait_for_load_state()
    # page.get_by_role("button", name="Change Password").click()
    # page.wait_for_load_state()

    # #response message
    # if page.get_by_text("Successfully changed password").is_visible():
    #     print("✅ Password changed!")
    # else:
    #     print("❌ Change password")


    # # Forgot Password
    # page.goto("http://10.111.29.139:4950/")
    # page.get_by_role("button", name="Login").click()
    
    # page.get_by_text("Forgot Password?").click()
    # page.locator("form div").nth(1).click()
    # page.get_by_role("textbox").fill("dakono7326@jparksky.com")
    # page.get_by_role("button", name="Get Reset Link").click()


    # if page.get_by_text("Get Reset Link").is_visible():
    #     print("✅ Reset Password!")
    # else:
    #     print("❌ Reset Password")  #..........................#### DONE
  
  
    browser.close()