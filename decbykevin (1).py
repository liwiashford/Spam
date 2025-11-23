# Decode done by @kevinpy
import time
import json
import os
import sys
from instagrapi import Client

# ============================================================================
# RAYSIST SPAM - Instagram Group Spammer with Target Replacement
# ============================================================================
LONG_SPAM_MESSAGES = [
    """ㅤ ㅤ⁀<HATER> 𝘉𝘏𝘎𝘕𝘈 𝘕𝘈𝘏𝘐 𝘉𝘈𝘊𝘏𝘖 𝘛𝘜𝘔𝘏𝘈𝘙𝘐 𝘔𝘈 𝘊𝘏𝘖𝘋𝘜𝘎𝘈 𝘚𝘈𝘈𝘓 𝘉𝘏𝘈𝘙;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;<HATER> 𝘉𝘏𝘎𝘕𝘈 𝘕𝘈𝘏𝘐 𝘉𝘈𝘊𝘏𝘖 𝘛𝘜𝘔𝘏𝘈𝘙𝘐 𝘔𝘈 𝘊𝘏𝘖𝘋𝘜𝘎𝘈 𝘚𝘈𝘈𝘓 𝘉𝘏𝘈𝘙<HATER> 𝘉𝘏𝘎𝘕𝘈 𝘕𝘈𝘏𝘐 𝘉𝘈𝘊𝘏𝘖 𝘛𝘜𝘔𝘏𝘈𝘙𝘐 𝘔𝘈 𝘊𝘏𝘖𝘋𝘜𝘎𝘈 𝘚𝘈𝘈𝘓 𝘉𝘏𝘈𝘙;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;<HATER> 𝘉𝘏𝘎𝘕𝘈 𝘕𝘈𝘏𝘐 𝘉𝘈𝘊𝘏𝘖 𝘛𝘜𝘔𝘏𝘈𝘙𝘐 𝘔𝘈 𝘊𝘏𝘖𝘋𝘜𝘎𝘈 𝘚𝘈𝘈𝘓 𝘉𝘏𝘈𝘙<HATER> 𝘉𝘏𝘎𝘕𝘈 𝘕𝘈𝘏𝘐 𝘉𝘈𝘊𝘏𝘖 𝘛𝘜𝘔𝘏𝘈𝘙𝘐 𝘔𝘈 𝘊𝘏𝘖𝘋𝘜𝘎𝘈 𝘚𝘈𝘈𝘓 𝘉𝘏𝘈𝘙;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;<HATER> 𝘉𝘏𝘎𝘕𝘈 𝘕𝘈𝘏𝘐 𝘉𝘈𝘊𝘏𝘖 𝘛𝘜𝘔𝘏𝘈𝘙𝘐 𝘔𝘈 𝘊𝘏𝘖𝘋𝘜𝘎𝘈 𝘚𝘈𝘈𝘓 𝘉𝘏𝘈𝘙<HATER> 𝘉𝘏𝘎𝘕𝘈 𝘕𝘈𝘏𝘐 𝘉𝘈𝘊𝘏𝘖 𝘛𝘜𝘔𝘏𝘈𝘙𝘐 𝘔𝘈 𝘊𝘏𝘖𝘋𝘜𝘎𝘈 𝘚𝘈𝘈𝘓 𝘉𝘏𝘈𝘙;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;<HATER> 𝘉𝘏𝘎𝘕𝘈 𝘕𝘈𝘏𝘐 𝘉𝘈𝘊𝘏𝘖 𝘛𝘜𝘔𝘏𝘈𝘙𝘐 𝘔𝘈 𝘊𝘏𝘖𝘋𝘜𝘎𝘈 𝘚𝘈𝘈𝘓 𝘉𝘏𝘈𝘙<HATER> 𝘉𝘏𝘎𝘕𝘈 𝘕𝘈𝘏𝘐 𝘉𝘈𝘊𝘏𝘖 𝘛𝘜𝘔𝘏𝘈𝘙𝘐 𝘔𝘈 𝘊𝘏𝘖𝘋𝘜𝘎𝘈 𝘚𝘈𝘈𝘓 𝘉𝘏𝘈𝘙;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;;<HATER> 𝘉𝘏𝘎𝘕𝘈 𝘕𝘈𝘏𝘐 𝘉𝘈𝘊𝘏𝘖 𝘛𝘜𝘔𝘏𝘈𝘙𝘐 𝘔𝘈 𝘊𝘏𝘖𝘋𝘜𝘎𝘈 𝘚𝘈𝘈𝘓 𝘉𝘏𝘈𝘙""",

    """<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/<HATER> ᴛEʀI MᴀA ᴋI xHᴜT ʀAɴDʏKᴇ_/─ ⚡︎⚡︎""",

    """🔥 RAYSIST ATTACKING <HATER> 🔥 """ * 100 + " <HATER> IS UNDER ATTACK! " * 50 + "⚡" * 200,
]

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_banner():
    colors = {
        'red': '\033[91m', 'yellow': '\033[93m', 'green': '\033[92m',
        'cyan': '\033[96m', 'blue': '\033[94m', 'magenta': '\033[95m',
        'white': '\033[97m', 'bold': '\033[1m', 'reset': '\033[0m'
    }

    clear_screen()
    print(f"{colors['cyan']}{colors['bold']}")
    print("╔" + "═"*50 + "╗")
    print("║" + " "*50 + "║")
    print("║" + "    █▀█ ▄▀█ █▄█ █▀ █ █▀ ▀█▀".center(50) + "║")
    print("║" + "    █▀▄ █▀█ ░█░ ▄█ █ ▄█ ░█░".center(50) + "║")
    print("║" + " "*50 + "║")
    print("║" + "INSTAGRAM GROUP SPAMMER ".center(50) + "║")
    print("║" + "Loop Mode + Target Replacement 🔥".center(50) + "║")
    print("║" + " "*50 + "║")
    print("╚" + "═"*50 + "╝")
    print(colors['reset'])

def login_via_username_password():
    """Login using username and password - crash-free"""
    print("\n[LOGIN] Username/Password Method")
    try:
        username = input("Enter username: ").strip()
        password = input("Enter password: ").strip()

        if not username or not password:
            print("[✗] Username and password required")
            return None

        cl = Client()
        print("\n[*] Logging in...")
        cl.login(username, password)
        print(f"[✓] Login successful: {cl.username}")
        return cl
    except KeyboardInterrupt:
        print("\n[!] Login cancelled")
        return None
    except Exception as e:
        print(f"[✗] Login failed: {e}")
        return None

def login_via_session():
    """Login using session ID - crash-free"""
    print("\n[LOGIN] Session ID Method")
    try:
        session_id = input("Enter session ID: ").strip()

        if not session_id:
            print("[✗] Session ID required")
            return None

        cl = Client()
        print("\n[*] Logging in...")
        cl.login_by_sessionid(session_id)
        print(f"[✓] Login successful: {cl.username}")
        return cl
    except KeyboardInterrupt:
        print("\n[!] Login cancelled")
        return None
    except Exception as e:
        print(f"[✗] Login failed: {e}")
        return None

def send_message_api_method_1(cl, thread_id, message):
    """API Method 1: direct_send"""
    try:
        cl.direct_send(message, thread_ids=[thread_id])
        return True
    except:
        return False

def send_message_api_method_2(cl, thread_id, message):
    """API Method 2: direct_send_text"""
    try:
        cl.direct_send_text(message, thread_ids=[thread_id])
        return True
    except:
        return False

def send_message_api_method_3(cl, thread_id, message):
    """API Method 3: Private API broadcast"""
    try:
        url = "https://i.instagram.com/api/v1/direct_v2/threads/broadcast/text/"
        data = {
            "recipient_users": "[]",
            "action": "send_item",
            "thread_ids": f'["{thread_id}"]',
            "text": message
        }
        cl.private.post(url, data=data)
        return True
    except:
        return False

def send_message_api_method_4(cl, thread_id, message):
    """API Method 4: Thread items endpoint"""
    try:
        endpoint = f"https://i.instagram.com/api/v1/direct_v2/threads/{thread_id}/items/"
        cl.private.post(endpoint, data={"text": message, "action": "send_item"})
        return True
    except:
        return False

def send_message_api_method_5(cl, thread_id, message):
    """API Method 5: GraphQL endpoint"""
    try:
        variables = {"thread_fbid": thread_id, "message_text": message}
        payload = {"doc_id": "7239068969500939", "variables": json.dumps(variables)}
        cl.private.post("https://www.instagram.com/api/graphql/", data=payload)
        return True
    except:
        return False

def send_message_all_methods(cl, thread_id, message):
    """Try all API methods until one succeeds - crash-free"""
    methods = [
        ("direct_send", send_message_api_method_1),
        ("direct_send_text", send_message_api_method_2),
        ("private_broadcast", send_message_api_method_3),
        ("thread_items", send_message_api_method_4),
        ("graphql", send_message_api_method_5)
    ]

    for method_name, method_func in methods:
        try:
            if method_func(cl, thread_id, message):
                return method_name
        except:
            continue

    return None

def get_spam_delay():
    """Get spam delay from user - crash-free"""
    print("\n[SPAM DELAY] Configuration")
    print("=" * 50)
    try:
        delay = float(input("Enter delay between messages (seconds): ").strip())
        if delay < 0.1:
            print("[!] Minimum delay is 0.1s, setting to 0.1s")
            return 0.1
        return delay
    except KeyboardInterrupt:
        print("\n[!] Cancelled")
        return None
    except:
        print("[!] Invalid input, using default 1.0s")
        return 1.0

def replace_target_in_messages(target_name):
    """Replace <HATER> with target name in all messages"""
    replaced_messages = []
    for msg in LONG_SPAM_MESSAGES:
        replaced_msg = msg.replace("<HATER>", target_name)
        replaced_messages.append(replaced_msg)
    return replaced_messages

def spam_group_loop(cl, thread_id, messages, delay, target_name):
    """Spam the group in infinite loop - crash-free"""
    print(f"\n[SPAM] Starting infinite spam loop...")
    print(f"[*] Target: {target_name}")
    print(f"[*] Thread ID: {thread_id}")
    print(f"[*] Delay: {delay}s")
    print(f"[*] Messages: {len(messages)} variations")
    print(f"[*] Press Ctrl+C to stop\n")
    print("=" * 50)

    success_count = 0
    fail_count = 0
    msg_index = 0

    try:
        while True:
            # Cycle through messages
            message = messages[msg_index % len(messages)]

            try:
                method = send_message_all_methods(cl, thread_id, message)

                if method:
                    success_count += 1
                    print(f"[{success_count + fail_count}] ✓ Sent to {target_name} via {method} | Success: {success_count} | Failed: {fail_count}")
                else:
                    fail_count += 1
                    print(f"[{success_count + fail_count}] ✗ Failed to {target_name} | Success: {success_count} | Failed: {fail_count}")
            except Exception as e:
                fail_count += 1
                print(f"[{success_count + fail_count}] ✗ Error: {e}")

            msg_index += 1
            time.sleep(delay)

    except KeyboardInterrupt:
        print(f"\n\n[!] Spam stopped by user")
        print(f"[*] Total messages sent: {success_count}")
        print(f"[*] Failed: {fail_count}")
        print(f"[*] Target was: {target_name}")
        if success_count > 0:
            print(f"[%] Success Rate: {(success_count/(success_count+fail_count))*100:.1f}%")

def main():
    print_banner()

    # Step 1: Login
    print("\n[STEP 1/4] LOGIN")
    print("=" * 50)
    print("1. Username/Password")
    print("2. Session ID")
    print("=" * 50)

    try:
        login_choice = input("\nSelect login method (1-2): ").strip()
    except KeyboardInterrupt:
        print("\n[!] Cancelled")
        return

    if login_choice == "1":
        cl = login_via_username_password()
    elif login_choice == "2":
        cl = login_via_session()
    else:
        print("[✗] Invalid choice")
        return

    if not cl:
        print("[✗] Login failed, exiting...")
        return

    # Step 2: Get thread ID
    print("\n[STEP 2/4] TARGET GROUP")
    print("=" * 50)
    try:
        thread_id = input("Enter Instagram thread/group ID: ").strip()
    except KeyboardInterrupt:
        print("\n[!] Cancelled")
        return

    if not thread_id:
        print("[✗] Thread ID required")
        return

    # Step 3: Get spam delay
    print("\n[STEP 3/4] SPAM SPEED")
    delay = get_spam_delay()

    if delay is None:
        return

    # Step 4: Get target name
    print("\n[STEP 4/4] TARGET NAME")
    print("=" * 50)
    print("[*] Enter the target name to replace in spam messages")
    print("[*] This will replace <HATER> with your target")
    print("=" * 50)

    try:
        target_name = input("\nEnter target name: ").strip()
    except KeyboardInterrupt:
        print("\n[!] Cancelled")
        return

    if not target_name:
        print("[✗] Target name required")
        return

    # Replace target in messages
    personalized_messages = replace_target_in_messages(target_name)

    print(f"\n[✓] Messages personalized for: {target_name}")
    print(f"[*] Replaced <HATER> with {target_name} in all messages")

    # Start infinite spam loop
    spam_group_loop(cl, thread_id, personalized_messages, delay, target_name)

    print("\n[*] Raysist Spam completed. Thank you!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[!] Program terminated by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n[✗] Unexpected error: {e}")
        print("[*] Restarting may help...")
        sys.exit(1)

