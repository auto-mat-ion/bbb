import time
import platform
from datetime import timedelta, datetime, timezone
import os
import sys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

from selenium.webdriver.support import expected_conditions as EC
from seleniumbase import Driver

import json
from pathlib import Path


import requests
import random


# THE_BASE_DIR = os.path.dirname(os.path.abspath(__file__))

THE_BASE_DIR = "C:\\Users\\Administrator\\Desktop\\crds\\bbb"
# THE_BASE_DIR = os.path.dirname(os.path.abspath(__file__))

chrome_location = os.path.normpath(
    os.path.join(THE_BASE_DIR, "utils/chromedriver/chrome.exe")
)
user_data_dir = os.path.normpath(os.path.join(THE_BASE_DIR, "utils/cprofile"))

logfile_dir = os.path.normpath(os.path.join(THE_BASE_DIR, "utils/log.txt"))

cards_csv = os.path.normpath(os.path.join(THE_BASE_DIR, "output_data/cards.csv"))

chats_txt = os.path.normpath(os.path.join(THE_BASE_DIR, "utils/chats.txt"))

SIDEMAR_CARDS_BTN = (
    By.CSS_SELECTOR,
    'a[data-test-id="sidebarAllYourAccount__cards"]',
)

CARD_DETAILS_MAIN_DIV_ELEMENT = (By.CSS_SELECTOR, 'div[class*="divide-y"]')
SECURITY_CODE_INPUT_ELEMENT = (By.CSS_SELECTOR, 'input[name="code"]')
SECURITY_CODE_INPUT_ELEMENT2 = (
    By.CSS_SELECTOR,
    'div[data-test-id="codeContainer"] > div > div',
)
SHOW_C_DERAILS_ELEMENT = (By.CSS_SELECTOR, 'button[class*="inline-block"]')
ADD_C_PINK_BTN_ELEMENT = (By.CSS_SELECTOR, 'div[class*=" outline-pink"][role="button"]')
DEBIT_CARD_PARENT_ELEMENT = (By.CSS_SELECTOR, 'div[class*="space-x-1"]')
ADD_D_C_BUTTON_ELEMENT = (By.CSS_SELECTOR, 'button[class*="inline-block "]')
PREFERRED_NAME_INPUT_ELEMENT = (By.CSS_SELECTOR, 'input[id="description"]')
NEXT_AFTER_NAME_BUTTON_ELEMENT = (By.CSS_SELECTOR, 'button[class*="inline-block "]')
GET_YOUR_B_BTN_ELEMENT = (By.CSS_SELECTOR, 'button[class*="inline-block "]')
NICE_BTN_ELEMENT = (By.CSS_SELECTOR, 'button[class*="inline-block "]')
RIGHT_BUTTON_SWIPER_ELEMENT = (By.CSS_SELECTOR, 'i[class*="swiper-arrow-right "]')
LEFT_BUTTON_SWIPER_ELEMENT = (By.CSS_SELECTOR, 'i[class*="swiper-arrow-left "]')
H1_TAG_ELEMENT = (By.TAG_NAME, "h1")
CHOLDER_NAME_ELEMENT = (
    By.CSS_SELECTOR,
    'button[aria-haspopup="menu"]',
)
FIRST_CODE_ELEMENT = (By.CSS_SELECTOR, 'div[data-test-id="codeContainer"]>div>div')
CLOSE_SHOW_PPUP_ELEMENT = (By.CSS_SELECTOR, 'div[aria-label="Close popup"]')
BLOCK_CARD_WARNING_ELEMENT = (By.CSS_SELECTOR, 'div[class*="text-center text-red"]')
HOME_S_BTN_ELEMENT = (By.CSS_SELECTOR, 'a[data-test-id="sidebarAllYourAccount__home"]')
CARD_S_BTN_ELEMENT = (By.CSS_SELECTOR, 'a[href*="settings"]')
BLOCK_1_BTN_ELEMENT = (By.CSS_SELECTOR, 'button[class*="border-red"]')
BLOCK_2_BTN_ELEMENT = (By.CSS_SELECTOR, 'button[class*="w-1/2"][class*="border-red"]')
AUTH_MICROSOFT_CARD_ELEMENT = (By.CSS_SELECTOR, 'a[class*="inline-block "]')
AUTH_BTN_GREEN_ELEMENT = (By.CSS_SELECTOR, 'button[class*="border-green"]')
CONFIRM_PYMT_BTN_ELEMENT = (By.CSS_SELECTOR, 'button[class*="bg-blue"]')
USER_NAME_MENU_ELEMENTS_ELEMENT = (By.CSS_SELECTOR, 'div[role="menuitem"]')
CHOLDER_ACTUAL_NAME_ELEMENT_ELEMENT = (By.CSS_SELECTOR, 'div[class*="leading-tight"]')
DONE_LABEL_ELEMENT = (By.CSS_SELECTOR, 'div[class="text-3xl font-semibold"]')
DONE_PAGE_BACK_BTN_ELEMENT = (
    By.CSS_SELECTOR,
    'div[role="button"][class*="inline-block"]',
)
IMMEDIATE_BACK_BTN_ELEMENT = (
    By.CSS_SELECTOR,
    'div[class*="inline-block"][role="button"]',
)
DISMISS_PAYMENT_BTN = (
    By.CSS_SELECTOR,
    'button[class*="text-center transition-colors p-0 font-bold text-blue"]',
)


def enter_card_name(name):
    try:
        name_input = wait.until(
            EC.visibility_of_element_located(PREFERRED_NAME_INPUT_ELEMENT)
        )
        name_input.clear()
        name_input.send_keys(name)
        return True
    except Exception as e:
        log(f"Error entering card name: {e}")
        return False


def click_c_sidebar_btn():
    try:
        sidebar_btn = wait.until(EC.visibility_of_element_located(SIDEMAR_CARDS_BTN))
        sidebar_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking sidebar cards button: {e}")
        return False


def click_home_sidebar_btn():
    try:
        sidebar_btn = wait.until(EC.visibility_of_element_located(HOME_S_BTN_ELEMENT))
        sidebar_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking sidebar home button")
        return False


def click_card_settings_btn():
    try:
        card_settings_btn = wait.until(
            EC.visibility_of_element_located(CARD_S_BTN_ELEMENT)
        )
        card_settings_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking card settings button")
        return False


def click_block_1_btn():
    try:
        block_1_btn = wait.until(EC.visibility_of_element_located(BLOCK_1_BTN_ELEMENT))
        block_1_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking block 1 button")
        return False


def click_block_2_btn():
    try:
        block_2_btn = wait.until(EC.visibility_of_element_located(BLOCK_2_BTN_ELEMENT))
        block_2_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking block 2 button")
        return False


def remove_card():
    try:
        if click_c_sidebar_btn():
            log("Clicked sidebar cards button.")
        else:
            log("Failed to click sidebar cards button.")
            return False
        time.sleep(1)
        if click_card_settings_btn():
            log("Clicked card settings button.")
        else:
            log("Failed to click card settings button.")
            return False
        time.sleep(1)
        if click_block_1_btn():
            log("Clicked block card button.")
        else:
            log("Failed to click block card button.")
            return False
        time.sleep(1)
        if click_block_2_btn():
            log("Clicked block permanently button.")
        else:
            log("Failed to click block permanently button.")
            return False
        time.sleep(1)
        if click_block_2_btn():
            log("Clicked confirm block permanently button.")
        else:
            log("Failed to click confirm block permanently button.")
            return False
        time.sleep(1)
        return True
    except Exception as e:
        log(f"Error removing card: {e}")
        return False


def remove_n_cards(n):
    try:
        fails = 0
        for i in range(n):
            log(f"Removing card {i + 1} of {n}...")
            if not remove_card():
                fails += 1
                log("Failed to remove a card.")
                if fast_block_card_warning():
                    print("Speed warning shown!")
                    driver.refresh()
                    time.sleep(60)
                    wait_for_relogin()
                else:
                    print("Speed warning not shown!")
                    if fails > 3:
                        driver.refresh()
                        time.sleep(30)
                        wait_for_relogin()
                        fails = 0
            else:
                log(f"Card {i + 1} removed successfully.")
            time.sleep(3)
            print("=" * 50)
        return True
    except Exception as e:
        log(f"Error removing cards: {e}")
        return False


def fast_block_card_warning():
    try:
        warning_element = wait.until(
            EC.visibility_of_element_located(BLOCK_CARD_WARNING_ELEMENT)
        )
        return "using the bunq app faster than expected" in warning_element.text.lower()
    except Exception as e:
        # log(f"Error clicking block card warning: {e}")
        return False


def close_show_ppup():
    try:
        sidebar_btn = wait.until(
            EC.visibility_of_element_located(CLOSE_SHOW_PPUP_ELEMENT)
        )
        sidebar_btn.click()
        return True
    except Exception as e:
        # log(f"Error clicking close popup button: {e}")
        return False


def log(message, log_file=logfile_dir):
    try:
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}")
        with open(log_file or "log.txt", "a", encoding="utf-8") as f:
            f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {message}\n")
    except:
        pass


def is_cardholder_name_displayed():
    try:
        cholder_name = wait.until(
            EC.visibility_of_element_located(CHOLDER_NAME_ELEMENT)
        )
        return True
    except Exception as e:
        log(f"Error checking cardholder name: {e}")
        return False


def done_label_displayed():
    try:
        done_label = wait_long.until(
            EC.visibility_of_element_located(DONE_LABEL_ELEMENT)
        )
        return done_label.text.lower() == "done"
    except Exception as e:
        log(f"Error checking cardholder name: {e}")
        return False


def click_back_btn():
    try:
        back_btn = wait.until(
            EC.visibility_of_element_located(DONE_PAGE_BACK_BTN_ELEMENT)
        )
        back_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking back button: {e}")
        return False


def get_cardholder_name():
    try:
        cholder_name = wait.until(
            EC.visibility_of_element_located(CHOLDER_ACTUAL_NAME_ELEMENT_ELEMENT)
        )
        return cholder_name.text
    except Exception as e:
        log(f"Error getting cardholder name: {e}")
        return None


def click_add_digital_card():
    try:
        add_c_btn = wait.until(EC.visibility_of_element_located(ADD_D_C_BUTTON_ELEMENT))
        add_c_btn.click()
        time.sleep(1)
        return True
    except Exception as e:
        log(f"Error clicking add card button: {e}")
        return False


def click_debit_card():
    try:
        debit_card_parent = wait.until(
            EC.visibility_of_element_located(DEBIT_CARD_PARENT_ELEMENT)
        )
        debit_card_btn = debit_card_parent.find_elements(By.XPATH, "./*")[1]
        debit_card_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking debit card button: {e}")
        return False


def click_dismiss_btn():
    try:
        dismiss_btn = three_sec_wait.until(
            EC.visibility_of_element_located(DISMISS_PAYMENT_BTN)
        )
        dismiss_btn.click()
    except:
        log(f"Error clicking immediate back button: {e}")
        return False


def click_immediate_back_btn():
    try:
        back_btn = three_sec_wait.until(
            EC.visibility_of_element_located(IMMEDIATE_BACK_BTN_ELEMENT)
        )
        back_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking immediate back button: {e}")
        return False


def is_login_page():
    try:
        headers = three_sec_wait.until(
            EC.visibility_of_all_elements_located(H1_TAG_ELEMENT)
        )
        if "log in to your bunq account" in [i.text.lower() for i in headers]:
            return True
        return False
    except Exception as e:
        # log(f"Error checking login page: {e}")
        return False


def click_menu_element():
    try:
        cholder_name = wait.until(
            EC.visibility_of_element_located(CHOLDER_NAME_ELEMENT)
        )
        cholder_name.click()
        time.sleep(0.3)
        return True
    except Exception as e:
        log(f"Error checking cardholder name: {e}")
        return False


def click_next_user():
    try:
        current_user = get_cardholder_name()
        log(f"Current user: {current_user}")
        if click_menu_element():
            log("Clicked cardholder name menu.")
        else:
            log("Failed to click cardholder name menu.")
            return False
        time.sleep(0.3)
        menu_elements = wait.until(
            EC.visibility_of_all_elements_located(USER_NAME_MENU_ELEMENTS_ELEMENT)
        )
        current_user_element = [
            a for a in menu_elements if current_user.lower() in a.text.lower()
        ][0]
        # click next element or first element if current user is last
        current_index = menu_elements.index(current_user_element)
        next_index = (current_index + 1) % len(menu_elements)
        next_user_element = menu_elements[next_index]
        time.sleep(0.3)
        next_user_element.click()
        time.sleep(0.3)
        return True
    except Exception as e:
        log(f"Error clicking next user: {e}")
        return False


def authorize():
    if not click_next_user():
        wait_for_relogin()
    time.sleep(1)
    retry = 0
    status = True
    while status and retry < 3:
        status = auth_user()
        if status:
            retry = 0
        time.sleep(0.5)
        retry += 1


def auth_user():
    try:
        stage = "No auth prompt waiting."
        a_elements = wait.until(
            EC.visibility_of_all_elements_located(AUTH_MICROSOFT_CARD_ELEMENT)
        )
        retries = 3
        while (
            retries > 0
            and len(
                [
                    a
                    for a in a_elements
                    if "authorize your online payment" in a.text.lower()
                ]
            )
            == 0
        ):
            # log("No auth prompt waiting. Retrying...")
            time.sleep(1)
            a_elements = wait.until(
                EC.visibility_of_all_elements_located(AUTH_MICROSOFT_CARD_ELEMENT)
            )
            retries -= 1
        auth_elements = [
            a for a in a_elements if "authorize your online payment" in a.text.lower()
        ]
        auth_element = [
            a for a in a_elements if "authorize your online payment" in a.text.lower()
        ][random.randint(0, len(auth_elements) - 1)]
        log(f"Found payment waiting for authentication. Starting auth")
        auth_element.click()
        time.sleep(1)
        stage = "Accept button"
        accept_btn = wait.until(
            EC.visibility_of_element_located(AUTH_BTN_GREEN_ELEMENT)
        )
        log("Clicking accept button")
        accept_btn.click()
        time.sleep(1)
        stage = "Confirm payment button"
        confirm_btn = wait.until(
            EC.visibility_of_element_located(CONFIRM_PYMT_BTN_ELEMENT)
        )
        log(f"Clicking confirm payment button.")
        confirm_btn.click()
        time.sleep(1)
        enter_security_code(SECURITY_CODE)
        time.sleep(5)
        click_immediate_back_btn()
        # done_label_displayed()
        # time.sleep(0.5)
        # click_back_btn()
        print("==" * 10)
        return True
    except Exception as e:
        try:
            # if stage == "Confirm payment button":
            #     click_dismiss_btn()
            #     click_immediate_back_btn()
            log(f"Authorising user not done: {stage}")
        except:
            log(f"Authorising user not done: {e}")
        return False


def click_right_swiper_button():
    try:
        right_swiper_btn = wait.until(
            EC.visibility_of_element_located(RIGHT_BUTTON_SWIPER_ELEMENT)
        )
        right_swiper_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking right swiper button: {e}")
        return False


def click_right_swiper_button_10fold():
    try:
        right_swiper_btn = wait.until(
            EC.visibility_of_element_located(RIGHT_BUTTON_SWIPER_ELEMENT)
        )
        # for i in range(30):
        #     driver.execute_script("arguments[0].click();", right_swiper_btn)
        for i in range(30):
            right_swiper_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking right swiper button: {e}")
        return False


def click_left_swiper_button():
    try:
        left_swiper_btn = wait.until(
            EC.visibility_of_element_located(LEFT_BUTTON_SWIPER_ELEMENT)
        )
        left_swiper_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking left swiper button: {e}")
        return False


def click_add_c_button(driver):
    try:
        retries = 0
        fail_times = 0
        while retries < 120:
            try:
                cust_wait = WebDriverWait(driver, random.uniform(0.1, 0.5))
                add_c_btn = cust_wait.until(
                    EC.visibility_of_element_located(ADD_C_PINK_BTN_ELEMENT)
                )
                time.sleep(1)
                add_c_btn.click()
                return True
            except Exception as e:
                if not click_right_swiper_button_10fold():
                    if is_login_page():
                        return False
                    elif fail_times >= 3:
                        try:
                            driver.refresh()
                            time.sleep(2)
                            click_c_sidebar_btn()
                        except:
                            pass
                        fail_times = 0
                    fail_times += 1
                retries += 1
        return False
    except Exception as e:
        log(f"Error clicking add card button: {e}")
        return False


def click_show_c_details():
    try:
        show_c_details_btn = wait.until(
            EC.visibility_of_element_located(SHOW_C_DERAILS_ELEMENT)
        )
        show_c_details_btn.click()
        return True
    except Exception as e:
        log(f"Error clicking show card details button.")
        return False


def enter_security_code(code):
    try:
        security_code_input = wait.until(
            EC.presence_of_element_located(SECURITY_CODE_INPUT_ELEMENT)
        )
        security_code_input.send_keys(code)
        return True
    except Exception as e:
        try:
            click_dismiss_btn()
            click_immediate_back_btn()
            driver.refresh()
            time.sleep(30)
        except:
            log(f"Error dismissing and clicking immediate back button: {e}")
        log(f"Error entering security code.")
        return False


def read_c_details():
    try:
        all = wait.until(
            EC.visibility_of_element_located(CARD_DETAILS_MAIN_DIV_ELEMENT)
        )
        all_text = [i.text for i in all.find_elements(By.XPATH, "./*")]
        c_data = (
            True,
            {
                "card_index": all_text[0],
                "card_number": all_text[2].split("\n")[1].replace(" ", ""),
                "card_expiry": all_text[4].split("\n")[1],
                "card_cvv": all_text[5].split("\n")[1],
            },
        )
    except Exception as e:
        log(f"Error reading card details: {e}")
        c_data = (
            False,
            {
                "card_index": "None",
                "card_number": "None",
                "card_expiry": "None",
                "card_cvv": "None",
            },
        )
    return c_data


# save cards to a file
def save_cards_to_file(card_data, filename=cards_csv):
    try:
        with open(filename, "a") as f:
            f.write(
                f"{card_data['card_number']},{card_data['card_expiry']},{card_data['card_cvv']},{card_data['card_index']}\n"
            )
        log(f"Card details saved to {filename}")
    except Exception as e:
        log(f"Error saving card details to file: {e}")


def add_a_c(driver, security_code, c_name):
    try:
        if click_c_sidebar_btn():
            log("Clicked sidebar cards button.")
        else:
            log("Failed to click sidebar cards button.")
        if click_add_c_button(driver):
            log("Clicked add card button.")
        else:
            log("Failed to click add card button.")
            return False
        time.sleep(1)
        ### CARD STEPS
        if click_debit_card():
            log("Clicked debit card button.")
        else:
            log("Failed to click debit card button.")
            return False
        time.sleep(2)
        for _ in range(3):
            click_left_swiper_button()
            time.sleep(1)
        log("Swiped left to find the card.")
        if click_add_digital_card():
            log("Clicked add digital card button.")
        else:
            log("Failed to click add digital card button.")
            return False
        if enter_card_name(c_name):
            log(f"Entered card name: {c_name}")
        else:
            log("Failed to enter card name.")
            return False
        if click_add_digital_card():
            log("Clicked create button.")
        else:
            log("Failed to click create button.")
            return False
        time.sleep(7)
        retries = 0
        while retries < 5:
            if click_show_c_details():
                log("Clicked show card details button.")
            else:
                log("Failed to click show card details button.")
            time.sleep(1)
            if enter_security_code(security_code):
                log("Entered security code successfully.")
            else:
                log("Failed to enter security code.")
            time.sleep(11)
            status, c_details = read_c_details()
            if not status or len(c_details["card_number"]) < 10:
                log("Failed to read card details. Retrying...")
                close_show_ppup()
                retries += 1
                time.sleep(2)
            else:
                break
        if retries >= 5:
            log("Failed to read card details after multiple attempts.")
            return False
        else:
            log(f"Card details read successfully: {c_details}")
        if status:
            save_cards_to_file(c_details)
        else:
            log("Failed to read card details.")
            return False
        return True
    except Exception as e:
        log(f"Error adding a card: {e}")
        return False


TELEGRAM_BOT_TOKEN = "9143260359:AAGETfceTac458CAXMeX1Pm5bQVEPiYXuzw"


def send_telegram_messages(message):
    try:
        chats_file = chats_txt
        known_chat_ids = set()
        try:
            with open(chats_file, "r", encoding="utf-8") as chats_handle:
                known_chat_ids.update(
                    line.strip() for line in chats_handle if line.strip()
                )
        except FileNotFoundError:
            pass
        chat_ids_to_save = set()
        try:
            response = requests.get(
                f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/getUpdates",
                timeout=15,
            )
            updates = (response.json() or {}).get("result", [])
            for update in updates:
                chat = (
                    (update.get("message") or {}).get("chat")
                    or (update.get("edited_message") or {}).get("chat")
                    or (update.get("channel_post") or {}).get("chat")
                    or (update.get("edited_channel_post") or {}).get("chat")
                    or {}
                )
                chat_id = chat.get("id")
                if chat_id is not None:
                    chat_ids_to_save.add(str(chat_id))
        except Exception as e:
            log(f"Error checking for new Telegram chats: {e}")
        new_chat_ids = chat_ids_to_save - known_chat_ids
        with open(chats_file, "a", encoding="utf-8") as chats_handle:
            for chat_id in sorted(new_chat_ids):
                chats_handle.write(f"{chat_id}\n")
        with open(chats_file, "r", encoding="utf-8") as chats_handle:
            chat_ids = list(
                dict.fromkeys(line.strip() for line in chats_handle if line.strip())
            )
        for chat_id in chat_ids:
            url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
            payload = {"chat_id": chat_id, "text": message}
            try:
                response = requests.post(url, data=payload, timeout=15)
                if response.status_code == 200:
                    log(f"Telegram message sent successfully to chat {chat_id}.")
                else:
                    log(
                        f"Failed to send Telegram message to chat {chat_id}. "
                        f"Status code: {response.status_code}"
                    )
            except Exception as e:
                log(f"Error sending Telegram message to chat {chat_id}: {e}")
        return True
    except Exception as e:
        log(f"Error sending Telegram message: {e}")
        return False


def wait_for_relogin():
    try:
        if is_login_page():
            log("Logged out. Waiting for relogin...")
            send_telegram_messages("Logged out. Please relogin to bunq account.")
        else:
            print("Login page not displayed. User still logged in")
            return True
        while is_login_page() or not is_cardholder_name_displayed():
            time.sleep(1)
        send_telegram_messages("User logged in successfully.")
        log("User logged in successfully.")
        time.sleep(10)
        return True
    except Exception as e:
        log(f"Error waiting for relogin: {e}")
        return False


def create_cs_process(num_c, security_code, starting_c_num):
    try:
        wait_for_relogin()
        try:
            driver.refresh()
            time.sleep(10)
        except Exception as e:
            log(f"Error refreshing the page: {e}")
        for i in range(num_c):
            if i % 3 == 0 and i != 0:
                log("Refreshing the page to avoid memory error.")
                try:
                    driver.refresh()
                    time.sleep(30)
                except Exception as e:
                    log(f"Error refreshing the page: {e}")
            log(f"Creating card {i + 1} of {num_c}...")
            if not add_a_c(driver, security_code, i + starting_c_num):
                log("Failed to add a card.")
            else:
                log(f"Card {i + 1} created successfully.")
            time.sleep(2)
            print("=" * 50)
            wait_for_relogin()
        return True
    except Exception as e:
        log(f"Error creating cards: {e}")
        return False


def unhandled_auth_process(driver):
    refresher = 0
    wait_for_relogin()
    while True:
        try:
            authorize()
            log("--" * 10)
            time.sleep(1)
            if refresher % 15 == 0:
                driver.refresh()
                time.sleep(45)
                wait_for_relogin()
            refresher += 1
        except Exception as e:
            log(f"Error in unhandled authorization process: {e}")
            driver.refresh()


def load_settings(settings_path: str | Path | None = None) -> tuple[int, str, str]:
    path = (
        Path(settings_path)
        if settings_path is not None
        else Path(THE_BASE_DIR + "/settings.json").with_name("settings.json")
    )
    with path.open(encoding="utf-8") as settings_file:
        settings = json.load(settings_file)
    if not isinstance(settings, dict):
        raise ValueError("settings.json must contain a JSON object")
    number_cards = settings.get("NUMBER_CARDS")
    security_code = settings.get("SECURITY_CODE")
    proxy = settings.get("PROXY")
    f_c_n = settings.get("FIRST_CARD_NAME")
    if type(number_cards) is not int or number_cards <= 0:
        raise ValueError("NUMBER_CARDS must be a positive integer")
    if not isinstance(security_code, str) or not security_code:
        raise ValueError("SECURITY_CODE must be a non-empty string")
    if not isinstance(proxy, str) or not proxy:
        raise ValueError("proxy must be a non-empty string")
    return number_cards, security_code, proxy, f_c_n


NUMBER_CARDS, SECURITY_CODE, PROXY, FIRST_CARD_NAME = load_settings()

driver = Driver(
    uc=True,
    proxy=PROXY,
    binary_location=chrome_location,
    locale_code="en",
)

driver.maximize_window()

time.sleep(3)
driver.get("https://web.bunq.com/")

three_sec_wait = WebDriverWait(driver, 3)
wait = WebDriverWait(driver, 10)
wait_long = WebDriverWait(driver, 45)

action = input(
    "Select action:\n1. Create cards\n2. Handle unhandled authorization\n3. Remove cards\nEnter 1, 2, or 3: "
)


if action == "1":
    create_cs_process(NUMBER_CARDS, SECURITY_CODE, FIRST_CARD_NAME)
elif action == "2":
    unhandled_auth_process(driver)
elif action == "3":
    remove_n_cards(NUMBER_CARDS)
else:
    log("Invalid action selected.")
