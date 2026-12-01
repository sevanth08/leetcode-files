"""
this is another project where i create my own api keys to get attendence from my college :

input:
USN:
DOB:

OUTPUT ATTENDENCE OF EACH SUBJECT:

EXPECTING ATLEAST ONE SUBJECT'S OOUTPUT:

"""


from playwright.sync_api import sync_playwright
from bs4 import BeautifulSoup
from getpass import getpass
import re

PORTAL_URL = "https://rnsit-students.contineo.in/parents/index.php"


def set_field(page, selector, value):
    field = page.locator(selector).first

    if field.count() == 0:
        return False

    if field.is_visible():
        field.fill(value)
    else:
        # Handle hidden fields where necessary
        field.evaluate(
            """(el, value) => {
                el.value = value;
                el.dispatchEvent(new Event('input', {bubbles:true}));
                el.dispatchEvent(new Event('change', {bubbles:true}));
            }""",
            value
        )

    return True


def login(page, usn, dob):

    print("\nOpening RNSIT portal...")
    page.goto(PORTAL_URL, wait_until="domcontentloaded")

    # Find likely USN input
    inputs = page.locator("input").evaluate_all("""
        els => els.map(el => ({
            name: el.name,
            id: el.id,
            type: el.type,
            placeholder: el.placeholder
        }))
    """)

    print("\nLogin form fields detected:")
    for item in inputs:
        print(item)

    usn_selector = None

    for item in inputs:
        description = (
            item["name"] + " " +
            item["id"] + " " +
            item["placeholder"]
        ).lower()

        if any(word in description for word in
               ["usn", "username", "user_id", "userid"]):
            usn_selector = (
                f"#{item['id']}" if item["id"]
                else f'input[name="{item["name"]}"]'
            )
            break

    if not usn_selector:
        print("\nCould not identify the USN field automatically.")
        usn_selector = input(
            "Enter the USN field CSS selector shown by inspection: "
        )

    if not set_field(page, usn_selector, usn):
        print("Could not fill the USN field.")
        return False

    # DOB format: DD/MM/YYYY
    try:
        dd, mm, yyyy = dob.split("/")
    except ValueError:
        print("Enter DOB in DD/MM/YYYY format.")
        return False

    # Your supplied HTML shows these DOB field IDs.
    date_fields = [
        ("#dd", dd),
        ("#mm", mm),
        ("#yyyy", yyyy)
    ]

    date_found = False

    for selector, value in date_fields:
        field = page.locator(selector).first

        if field.count() > 0:
            if field.evaluate("(el) => el.tagName") == "SELECT":
                field.select_option(label=value)
            else:
                field.fill(value)
            date_found = True

    if not date_found:
        print("DOB fields were not identified.")
        print("Please inspect the login form before proceeding.")
        return False

    # Your supplied HTML has a check() function that
    # converts DOB to YYYY-MM-DD and assigns it to passwd.
    page.evaluate("""
        if (typeof check === 'function') {
            check();
        }
    """)

    print("\nCredentials entered into the browser.")
    print("Please verify the form and complete login if required.")

    input("After successful login, press ENTER here...")

    return True


def extract_attendance(html):

    soup = BeautifulSoup(html, "html.parser")
    tables = soup.find_all("table")

    if not tables:
        print("\nNo attendance tables detected.")
        print("The page may use a JavaScript-based layout.")
        return

    print("\n" + "=" * 55)
    print("             RNSIT ATTENDANCE REPORT")
    print("=" * 55)

    found = False

    for table in tables:

        rows = table.find_all("tr")

        for row in rows:

            cells = [
                cell.get_text(" ", strip=True)
                for cell in row.find_all(["td", "th"])
            ]

            if not cells:
                continue

            found = True
            print(" | ".join(cells))

    if not found:
        print("No readable table rows found.")
        return

    print("\n" + "=" * 55)
    print("ATTENDANCE CALCULATION")
    print("=" * 55)

    print(
        "\nIf your portal shows attended and conducted "
        "class counts, we can calculate percentages "
        "from those actual columns once their structure "
        "is confirmed."
    )


def main():

    print("=" * 50)
    print("       PERSONAL ATTENDANCE TRACKER")
    print("                 RNSIT")
    print("=" * 50)

    usn = input("\nEnter your USN: ").strip()
    dob = getpass("Enter your DOB (DD/MM/YYYY): ").strip()

    if not usn or not dob:
        print("USN and DOB cannot be empty.")
        return

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        context = browser.new_context()
        page = context.new_page()

        try:

            success = login(page, usn, dob)

            if not success:
                return

            print("\nNavigate to your Attendance section.")

            input(
                "When subject-wise attendance is visible, "
                "press ENTER..."
            )

            print("\nFetching attendance...")

            html = page.content()

            extract_attendance(html)

        except Exception as error:
            print("\nAn error occurred:", error)

        finally:
            browser.close()


if __name__ == "__main__":
    main()
