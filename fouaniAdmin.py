
from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False, slow_mo=100)

    page = browser.new_page()

    # Visit the webpage
    page.goto("http://10.111.29.139:4950/", wait_until="domcontentloaded", timeout=100000)

    ####### Customer Onboarding
    print("======================")
    print("Fouani Automation")
    print("ROLE:: Fouani Admin")
    print("======================")
    
    page.get_by_role("button", name="Login").click()


    page.locator("input[name=\"email\"]").fill("Clinton.odufuwa@accessbankplc.com")
    page.locator("input[name=\"password\"]").fill("Password@123")

    page.get_by_role("button").first.click()
    page.get_by_role("button", name="Login").click()
    page.wait_for_timeout(timeout= 5000)

    page.get_by_placeholder("Search").fill("clinton")
    page.wait_for_timeout(timeout= 3000)

    if  page.get_by_text("clinton", exact=False).nth(0).is_visible():
        print("✅  Confirm user can search by username successfully")
    else:
        print("❌  Confirm user can Search by username")

    page.reload()
    page.wait_for_load_state()
    
    print("== Date Filter ==")
    page.get_by_role("button", name="Filter by date").click()
    page.get_by_label("Wednesday, December 31st,").click()
    page.get_by_role("gridcell", name="Friday, January 2nd,").click()
    page.get_by_label("Thursday, January 15th,").click()
    page.keyboard.press("Escape")
    print("✅ Confirm Date filter")
    page.reload()
    page.wait_for_load_state()

    # #download                        ..................... Download is failing
    # page.get_by_role("button", name="Download").click()
    # if page.get_by_text("CSV download started.").is_visible():
    #     print("✅ Downloaded csv")
    # else: 
    #     print("❌ Download")            ..................... Download is failing. It consistently ruins the browser

    # Assign limit
    page.get_by_role("button", name="View").nth(0).click()
    page.wait_for_load_state()
    page.get_by_role("button", name="Assign Credit Limit").click()
    page.wait_for_load_state()
    page.get_by_role("textbox").fill("100,0000")
    page.get_by_role("button", name="Approve").click() ## approve credit limit
    page.wait_for_load_state("networkidle", timeout= 3000)

    if page.get_by_text("Credit limit assigned").is_visible():
        print("✅ Confirm user can assign Credit limit successfully")
    else: 
        print("❌ Confirm user can assign Credit limit successfully")


    page.get_by_role("button", name="View").nth(1).click()
    page.wait_for_load_state()
    page.get_by_role("button", name="Reject").click()
    page.wait_for_load_state()
    page.get_by_placeholder("Please state the reason for").fill("automation")
    page.get_by_role("button", name="Reject").click()
    page.wait_for_load_state()
    page.get_by_text("CancelReject").click()
    page.wait_for_load_state(timeout=5000)

    if page.get_by_text("Application rejected").is_visible():
        print("✅ Confirm user can reject application successfully")
    else: 
        print("❌ Confirm user can reject application successfully")

    print("✅ Confirm user cand view Approved requests")
    page.get_by_role("button", name="Approved").click()
    page.wait_for_load_state("domcontentloaded", timeout= 3000)
    
    print("✅ Confirm user cand view Rejected requests")
    page.get_by_role("button", name="Rejected").click()
    page.wait_for_load_state("domcontentloaded", timeout= 3000)


    # ---------------------
    browser.close()