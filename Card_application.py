
from playwright.sync_api import sync_playwright
import re
import os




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

    print("== Starting Application ==")
    page.get_by_role("button", name="Start Application").click()
    page.get_by_text("here").click()

    page.locator(".css-19bb58m").first.click()
    page.get_by_role("option", name="Mr", exact=True).click()
    page.locator("input[name=\"preferredName\"]").fill("Joan Davids")
    page.locator(".css-16oj2j9-control > .css-hlgwow > .css-19bb58m").first.click()
    page.get_by_role("option", name="Male", exact=True).click()
    page.locator("input[name=\"lga\"]").fill("Test")
    page.locator("input[name=\"firstName\"]").fill("Joan")
    page.locator(".flex > div:nth-child(4) > .flex").click()
    page.locator("input[name=\"lastName\"]").fill("Davids")
    page.get_by_label("Choose date").click()
    page.get_by_text("February 2026").click()
    page.get_by_label("August").click()
    page.get_by_label("calendar view is open, switch").click()
    page.get_by_role("radio", name="1996").click()
    page.get_by_label("August", exact=True).click()
    page.get_by_role("gridcell", name="15").click()
    page.locator("div:nth-child(8) > .flex").click()
    page.locator("input[name=\"pob\"]").fill("Lagos")
    page.locator(".css-16oj2j9-control > .css-hlgwow > .css-19bb58m").first.click()
    page.get_by_role("option", name="Akwa Ibom").click()
    page.locator("input[name=\"residentialAddress\"]").fill("Testing")
    page.locator("input[name=\"phoneNumber\"]").fill("09199199282")
    page.locator("input[name=\"bvn\"]").fill("22837366532")

    page.locator("div:nth-child(15) > .relative > .css-b62m3t-container > .css-16oj2j9-control > .css-hlgwow > .css-19bb58m").click()
    page.get_by_role("option", name="Fouani Customer").click()


    file_path = os.path.abspath("Automated escrow.png")
    with page.expect_file_chooser() as fc_info:
        page.locator('img[alt="Upload"]').nth(0).click()
    file_chooser = fc_info.value
    file_chooser.set_files(file_path)

    with page.expect_file_chooser() as fc_info:
        page.locator('img[alt="Upload"]').nth(0).click()
    file_chooser = fc_info.value
    file_chooser.set_files(file_path)

    with page.expect_file_chooser() as fc_info:
        page.locator('img[alt="Upload"]').nth(0).click()
    file_chooser = fc_info.value
    file_chooser.set_files(file_path)

    with page.expect_file_chooser() as fc_info:
        page.locator('img[alt="Upload"]').nth(0).click()
    file_chooser = fc_info.value
    file_chooser.set_files(file_path)

    with page.expect_file_chooser() as fc_info:
        page.locator('img[alt="Upload"]').nth(0).click()
    file_chooser = fc_info.value
    file_chooser.set_files(file_path)
    page.locator("input[name=\"emailAddress\"]").fill(email)
    page.get_by_role("button", name="Continue").click()
    page.wait_for_load_state("networkidle")

    page.locator("div:nth-child(4) > div > .flex").first.click()
    page.locator("input[name=\"mothersMaidenName\"]").fill("Benny")
    page.get_by_placeholder("What is the name of your").click()
    page.locator("input[name=\"firstSchool\"]").fill("Test")
    page.locator(".flex > div:nth-child(3) > .flex").click()
    page.locator("input[name=\"nickname\"]").fill("Test")
    page.locator(".css-19bb58m").click()
    page.get_by_role("option", name="MUSHIN BRANCH").click()
    page.get_by_role("button", name="Continue").click()
    page.wait_for_load_state("networkidle")

    page.locator("div:nth-child(4) > div").first.click()
    page.get_by_role("option", name="Self Employed").click()
    page.locator("div:nth-child(4) > div:nth-child(2) > .flex").click()
    page.locator("input[name=\"occupation\"]").fill("test")
    page.get_by_placeholder("Employer/Business Name").click()
    page.locator("input[name=\"employerName\"]").click()
    page.locator("input[name=\"employerName\"]").fill("test")
    page.locator(".flex > div:nth-child(4) > .flex").click()
    page.locator("input[name=\"designation\"]").fill("test")
    page.locator("div:nth-child(6) > .flex").click()
    page.locator("input[name=\"officeAddress\"]").fill("testtest")
    page.locator("div:nth-child(5) > .flex").click()
    page.locator("input[name=\"yearsWithEmployer\"]").fill("10")
    page.locator("div").filter(has_text=re.compile(r"^Annual Income$")).nth(2).click()
    page.get_by_role("option", name="Million - 10 Million").click()
    page.locator("div:nth-child(7) > .flex").click()
    page.locator("input[name=\"city\"]").fill("test")
    with page.expect_file_chooser() as fc_info:
        page.locator('img[alt="Upload"]').nth(0).click()
    file_chooser = fc_info.value
    file_chooser.set_files(file_path)

    page.get_by_role("checkbox").click()
    page.locator("input[name=\"PrefferedLimit\"]").fill("20,000,0000")
    page.get_by_role("button", name="Continue").click()
    page.wait_for_load_state("networkidle")

    print("== Compliance ==")
    page.get_by_text("Customer Compliance Form").click()
    page.locator("div:nth-child(4) > div:nth-child(2) > .flex").click()
    page.locator("input[name=\"middleName\"]").fill("test")
    page.locator("div:nth-child(8) > .flex").first.click()
    page.locator("input[name=\"postalAddress\"]").fill("100001")
    page.locator("div:nth-child(9) > .flex").first.click()
    page.locator("input[name=\"HomePhoneNo\"]").fill("09199100188")
    page.locator("div:nth-child(10) > .flex").click()
    page.locator("input[name=\"OfficePhoneNo\"]").fill("10019991882")
    page.locator("div:nth-child(16) > .flex").click()
    page.locator("input[name=\"employerAddress\"]").fill("ibiyinka test")
    page.locator("div:nth-child(17) > .relative > .css-b62m3t-container > .css-16oj2j9-control > .css-hlgwow > .css-19bb58m").click()
    page.get_by_role("option", name="Driver's License").click()
    page.locator("div").filter(has_text=re.compile(r"^Place Of ID Issuance\*$")).nth(3).click()
    page.get_by_role("option", name="Anambra").click() 
        
    page.locator("form div").filter(has_text="Surname*Middle NameFirst Name").get_by_label("Choose date", exact=True).click()
    page.get_by_text("February 2026").click()
    page.get_by_label("August").click()
    page.get_by_role("gridcell", name="6", exact=True).click()

    page.locator("div:nth-child(6) > div > .flex > .MuiFormControl-root > .MuiInputBase-root > div > .MuiInputAdornment-root > .MuiButtonBase-root").first.click()
    page.get_by_role("radio", name="2024").click()
    page.get_by_label("June").click()
    page.get_by_role("gridcell", name="12").click()
    page.get_by_label("Choose date", exact=True).first.click()
    page.get_by_role("radio", name="2021").click()
    page.get_by_label("August").click()
    page.get_by_role("gridcell", name="19").click()
    page.locator("div:nth-child(6) > div:nth-child(3) > .flex").click()
    page.locator("input[name=\"VisaNumber\"]").fill("18881911111")


    page.get_by_label("Choose date", exact=True).first.click()
    page.get_by_role("radio", name="2014").click()
    page.get_by_label("August").click()
    page.get_by_role("gridcell", name="16").click()
    page.locator("div:nth-child(6) > div:nth-child(6) > .flex").click()
    page.locator("input[name=\"PassportNo\"]").fill("908654321")
    page.get_by_label("Choose date", exact=True).nth(1).click()
    page.get_by_role("radio", name="2021").click()
    page.get_by_label("September").click()
    page.get_by_role("gridcell", name="15").click()
    page.get_by_label("Choose date", exact=True).click()
    page.get_by_role("radio", name="2020").click()
    page.get_by_label("August").click()
    page.get_by_role("gridcell", name="9", exact=True).click()
    page.locator("div:nth-child(6) > div:nth-child(9) > .flex").click()
    page.locator("input[name=\"ResidentPermitNo\"]").fill("678890900")
    page.get_by_role("button", name="Submit").click()
    page.locator("div").filter(has_text=re.compile(r"^Required$")).nth(1).click()
    page.locator("input[name=\"IdNumber\"]").fill("8889900776")
    page.get_by_role("button", name="Submit").click()
    page.wait_for_load_state("domcontentloaded")

    ## review successful page    
    if page.get_by_text("Succeeded").is_visible():
        print("✅ Fouani application successful!")
    else:
        print("❌ Fouani application")
        
    page.wait_for_load_state("domcontentloaded")
    # validate status as pending
    if page.get_by_text("StatusPending").is_visible():
        print("✅ Application pending!")
    else:
        print("❌ Fouani application")

  
  
  
  
#       # ---------------------
#     context.close()
    browser.close()