
from playwright.sync_api import sync_playwright
import time

import random
import string


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False, slow_mo=900)

    page = browser.new_page()

    # Visit the webpage
    page.goto("http://10.111.29.139:4950/", wait_until="domcontentloaded", timeout=100000)

    print("======================")
    print("Fouani Automation")
    print("ROLE:: Backend Admin")
    print("======================")
    
    page.get_by_role("button", name="Login").click()
    
    page.locator("input[name=\"email\"]").fill("rukayat.bukoye@accessbankplc.com")
    page.get_by_placeholder("Password").fill("Password@123")
    page.get_by_role("button", name="Login").click()
    page.wait_for_load_state()

    #search
    page.get_by_placeholder("Search").click()
    page.get_by_placeholder("Search").fill("seyi")
    page.wait_for_timeout(timeout=10000)
    #confirm search
    if page.get_by_role("cell", name="Seyi").is_visible():
        print("✅ Confrim backend admin can search by userename!")
    else:
        print("❌ Confrim backend admin can search by userename")


    #Add user
    page.get_by_role("button", name="Add User").click()
    page.wait_for_load_state()
    #confrim add user page is visible
    if page.get_by_role("heading", name="Add User").is_visible():
        print("== Add User ==")
    else:
        print("")

    unique_id = ''.join(random.choices(string.ascii_letters, k=4))

    full_name = f"Auto{unique_id}"
    email =  f"ten{unique_id}@jparksky.com"

    page.locator("input[name=\"fullName\"]").fill(full_name)
    page.locator(".grid > div:nth-child(2) > .flex").click()
    page.locator("input[name=\"email\"]").fill(email)
    page.wait_for_load_state()
    page.get_by_role("button", name="Admin", exact=True).click()
    page.wait_for_load_state()
    page.locator(".grid > div:nth-child(3) > .flex").click()
    page.locator("input[name=\"phoneNumber\"]").fill("01922222282")
    page.get_by_role("button", name="Add User").click()
    page.wait_for_load_state("domcontentloaded") 
    #confirm add user update
    if page.get_by_text("Successfully registered user").is_visible():
        print("✅ Confrim backend admin can add new user")
    else:
        print("Investigate add new user")
    page.reload()

    #confirm user details update
    if page.get_by_role("cell", name=f"{full_name}", exact=True).is_visible():
        print("✅ User added successfully")
    else:
        print("❌ Add User")



    # Edit User        
    page.locator('svg.lucide-ellipsis').nth(1).click()
    page.get_by_role("button", name="Edit User").click()
    if page.get_by_role("heading", name="Edit User").is_visible():
        print("== Edit User ==")
    else:
        print("")

    unique_id = ''.join(random.choices(string.ascii_letters, k=2))

    new_name = f"Auto{unique_id}"

    page.locator("input[name=\"fullName\"]").fill(new_name)
    page.locator("input[name=\"phoneNo\"]").fill("01922222281")
    page.wait_for_load_state()
    page.locator(".css-19bb58m").click()
    page.wait_for_load_state()
    page.get_by_role("option", name="Fouani Admin").click()
    page.get_by_role("button", name="Edit User").click()
    page.wait_for_load_state()
    
    if page.get_by_text("Successfully updated user.").is_visible():
        print("✅ User edited successfully")
    else:
        print("❌ Investigate edit user")

    page.goto("http://10.111.29.139:4950/user-management")
    page.wait_for_load_state()

    # check on user details update
    
    if page.get_by_role("cell", name=f"{new_name}").is_visible():
        print("✅ Edited User updated successfully")
    else:
        print("❌ Edit User failed to update")
    page.wait_for_load_state()

    #View credit card applications
    page.get_by_role("button", name="User Management").click()
    page.wait_for_load_state()
    page.get_by_role("button", name="Credit Card App.").click()
    page.wait_for_timeout(timeout= 4000)

    if page.get_by_role("button", name="Credit Card Application").is_visible():
        print("✅ Confirm user can view credit card application")
    else:
        print("❌ Confirm user can view credit card application")
    page.wait_for_load_state()


    #View audit logs
    page.get_by_role("button", name="Credit Card Application").click()
    page.wait_for_load_state()
    page.get_by_role("button", name="Audit Logs").click()
    page.wait_for_load_state()
    
    if page.get_by_role("button", name="Audit Logs").is_visible():
        print("✅ Confirm user can view Audit Logs")
    else:
        print("❌  Confirm user can view audit Logs")
    page.wait_for_load_state()

    #Sign out
    page.get_by_role("button", name="Audit Logs").click()
    page.wait_for_load_state()
    page.get_by_role("button", name="Sign out").click()
    page.wait_for_load_state()

    if page.get_by_text("user logged out successfully").is_visible():
        print("✅ Logged out successfully")
    else:
        print("❌ Log out")
    
    browser.close()