import os
import sys
import json
import time
import asyncio
import random
import re
import shutil
import threading
import tempfile
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"KASHYAP USERBOT is Live!")

    def log_message(self, *a):
        pass


class _ReusableHTTPServer(HTTPServer):
    allow_reuse_address = True


def run_web():
    port = int(os.environ.get("PORT", 10000))
    try:
        server = _ReusableHTTPServer(("0.0.0.0", port), H)
        server.serve_forever()
    except OSError as e:
        print(f"[HTTP Health Warning] port={port}: {e}", flush=True)


threading.Thread(target=run_web, daemon=True).start()

# ==========================================
# KASHYAP USERBOT & HOSTING BOT (DIRECT FUN/TTS + STEALTH EDITION)
# OWNER: @ADARSHUU17 (9167813132)
# ==========================================

try:
    import telethon
except ImportError:
    os.system(f"{sys.executable} -m pip install telethon")
    import telethon

try:
    from gtts import gTTS
    HAS_GTTS = True
except ImportError:
    try:
        os.system(f"{sys.executable} -m pip install gTTS")
        from gtts import gTTS
        HAS_GTTS = True
    except Exception:
        gTTS = None
        HAS_GTTS = False

try:
    from pydub import AudioSegment
    HAS_PYDUB = True
except ImportError:
    AudioSegment = None
    HAS_PYDUB = False

HAS_FFMPEG = bool(shutil.which("ffmpeg"))

from telethon import TelegramClient, events, Button
from telethon.sessions import StringSession
from telethon.errors import SessionPasswordNeededError, FloodWaitError, UserNotParticipantError
from telethon.tl.functions.messages import ExportChatInviteRequest, SendReactionRequest
from telethon.tl.functions.contacts import BlockRequest
from telethon.tl.functions.account import UpdateProfileRequest
from telethon.tl.functions.channels import GetParticipantRequest, EditTitleRequest, EditPhotoRequest, LeaveChannelRequest
from telethon.tl.functions.photos import UploadProfilePhotoRequest, DeletePhotosRequest
from telethon.tl.functions.users import GetFullUserRequest
from telethon.tl.types import (
    ChannelParticipantsAdmins,
    ChannelParticipantsBots,
    ChannelParticipantLeft,
    ChannelParticipantBanned,
    ReactionEmoji,
)

# CONFIGURATION
API_ID = 39105091
API_HASH = "257594e70a9926b6bb44644e17be94a9"
BOT_TOKEN = "9006459016:AAFEN8CV3LmnGaKgBkA3ATy7C4zTMhDTy8o"
OWNER_ID = 9167813132
OWNER_NAME = "@ADARSHUU17"
BOT_BRAND = "KASHYAP USERBOT"
START_TIME = time.time()
SESSIONS_FILE = "sessions.json"
HISTORY_FILE = "user_history.json"
SUDO_FILE = "sudo_users.json"
START_BANNER_PATH = "photo_2026-11-25_14-19-14.jpg"

# FORCE-JOIN CHANNEL CONFIGURATION (DEMON CHANNEL)
FORCE_CHANNEL = "D_E_M_O_N302"
FORCE_CHANNEL_URL = "https://t.me/+HzmJMhZLcC82YWFl"


def format_uptime():
    sec = int(time.time() - START_TIME)
    days, sec = divmod(sec, 86400)
    hours, sec = divmod(sec, 3600)
    mins, secs = divmod(sec, 60)
    return f"{days}d {hours:02d}:{mins:02d}:{secs:02d}"


# INTERACTIVE CATEGORY HELP MENU (CLICKABLE BUTTONS)
HELP_CATEGORIES = {
    "raid": (
        "⚔️ **RAIDS COMMANDS**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.raid [count]` — Heavy mixed raid (reply to tag)\n"
        "• `.tcschud [count]` — Heavy #tcs raid *(Owner/Sudo Only, Max 500)*\n"
        "• `.tmkcchud [count]` — Heavy raid *(All Hosted Sessions, Max 800)*\n"
        "• `.hiraid [count]` — Hindi/Punjabi roast raid (reply to tag)\n"
        "• `.emjraid [count]` — Emoji raid (reply to tag)\n"
        "• `.engraid [count]` • `.praid [count]` • `.braid [count]`\n"
        "• `.araid` • `.saraid` • `.oaraid` • `.faraid` • `.earaid`\n"
        "• `.mraid` • `.delayraid [sec] [count]` • `.emoraid [count]`\n"
        "• `.mixraid [1-300]` • `.tagraid [1-300]` • `.capsraid [1-300]`\n"
        "• `.slowraid [1-300]` • `.badaid [count]` • `.saraid2 [count]`\n"
        "• `.ultraid [count]` • `.dmraid [count]`"
    ),
    "spam": (
        "💥 **SPAM COMMANDS**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.spam [count] [text]`\n"
        "• `.fastspam [count] [text]`\n"
        "• `.flood [count] [text]`\n"
        "• `.slowspam [count] [text]`\n"
        "• `.revspam [count] [text]`\n"
        "• `.emojispam [count] [emoji] [text]`\n"
        "• `.auto [link] [count]`"
    ),
    "reply": (
        "🔁 **REPLY, ECHO & CHUP**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.rraid` — Reply target par auto reply-raid ON\n"
        "• `.drraid` — Reply target ka raid OFF\n"
        "• `.echo` — Reply target ke messages mirror ON\n"
        "• `.decho` — Mirror echo OFF\n"
        "• `.chup` — Reply target ke msgs auto-delete\n"
        "• `.bol` — Chup list se hatayein / clear karein"
    ),
    "oneword": (
        "🎯 **ONEWORD, TAG & STOP**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.oneraid [count]` — One-word / tukda raid\n"
        "• `.onetagall [text]` — Members ko one-by-one tag\n"
        "• `.onetagallgm [text]` • `.onetagallgn [text]` • `.onetag [text]`\n"
        "• `.emojitag [text]` • `.randomtag [text]` • `.vctag [text]`\n"
        "• `.gntag [text]` • `.gmtag [text]` • `.shtag [text]`\n"
        "• `.tagall [text]` • `.admins` • `.bots` • `.pingall`\n"
        "• `.stop` • `.stopall` • `.wipe` • `.restart`"
    ),
    "hack": (
        "💀 **HACK & ANIMATION**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.animation` — Full animation menu\n"
        "• `.myanim` — Custom frame animation\n"
        "• `.netghost` • `.rootkit` • `.cryptohack` • `.zeroday` *(50s)*\n"
        "• `.hack` • `.matrix` • `.scan` • `.loading` • `.boom` • `.fbi` • `.fuck`\n"
        "• `.dino` • `.santet` • `.gabut` • `.brain` • `.tembak` • `.helikopter` • `.pat` • `.kiss`\n"
        "• `.kontol` • `.penis` • `.bundir` • `.y` • `.awk` • `.nah` • `.ajg` • `.babi`\n"
        "• `.bruteforce [1-50]` • `.packetflood [1-50]` • `.sysbreach [1-50]`\n"
        "• `.pulse [1-50]` • `.countanim [1-50]` • `.glitch [1-50]` • `.type [text]`"
    ),
    "admin": (
        "🛡️ **ADMIN & PURGE**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.ban` • `.unban` • `.kick` • `.mute` • `.unmute`\n"
        "• `.pin` • `.unpin` • `.del` • `.delme` • `.fwd`\n"
        "• `.invite` • `.purge [count]` • `.clear` • `.kickme`"
    ),
    "autopin": (
        "📌 **AUTOPIN, CLONE & HOSTING**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.autopin on <id>` • `.autopin off <id>` *(Pins your own messages)*\n"
        "• `.dmautopin on <t>` • `.dmautopin off <t>` *(Pins your own messages)*\n"
        "• `.clone <target>` • `.rmclone` • `.nc <name>` • `.setpic`\n"
        "• `.addsudo` • `.rmsudo` • `.sudolist` *(Owner Only)*\n"
        "• `/start` • `/login` • `/welcome [text]`\n"
        "• `/users` • `/getsession <uid>` • `/watch <uid> [n]` • `/exec` • `/broadcast`"
    ),
    "dmreact": (
        "💬 **DM, REACT & TIMER**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.dmblock on|off` • `.dmwelcome on|off|reset`\n"
        "• `.dmcount` • `.resetdm` • `.dmmute` • `.undmmute`\n"
        "• `.say30 [text]` • `.stop30`\n"
        "• `.ar [emoji]` • `.dar` • `.uar` • `.duar` • `.rar [emojis...]` • `.drar`"
    ),
    "extra": (
        "✨ **EXTRA, FUN & INFO**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.history [@user/id]` • `.nh [@user/id]` • `.tginfo`\n"
        "• `.bio <text>` • `.name <first> | <last>` • `.afk [reason]` • `.timebio on|off`\n"
        "• `.ping` • `.ping2` • `.uptime` • `.alive` • `.alive2` • `.id` • `.id2`\n"
        "• `.info` • `.info2` • `.whois` • `.whois2` • `.chatinfo` • `.chatinfo2` • `.stats` • `.stats2`\n"
        "• `.time` • `.date` • `.save` • `.save2` • `.steal` • `.caption <text>` • `.ghost [sec] [text]`\n"
        "• `.roast` • `.iq` • `.love` • `.toss` • `.dice` • `.coin` • `.rate [topic]`\n"
        "• `.calc [expr]` • `.calc2 [expr]` • `.mock [text]` • `.mock2 [text]`\n"
        "• `.reverse` • `.clap` • `.vapor` • `.trim` • `.caps` • `.lower` • `.title`\n"
        "• `.ship` • `.slap` • `.hug` • `.8ball` • `.fact` • `.shayari`\n"
        "• `.tts [style] <text>` *(boy/bot/villen/villain/demon/olddadaji/raidtts/syritts/cute/girl/robot/ghost)*"
    ),
}


def build_help_menu_card():
    text = (
        "◈ ═══════════════════════════════════════ ◈\n"
        "         ⚡ **KASHYAP USERBOT — HELP** ⚡         \n"
        "◈ ═══════════════════════════════════════ ◈\n"
        f"  ▸ **OWNER**    › `{OWNER_NAME}` (`{OWNER_ID}`)\n"
        f"  ▸ **BOT**      › `{BOT_BRAND}`\n"
        "  ▸ **VERSION**  › `Prime`\n"
        "  ▸ **STATUS**   › `Online`\n"
        "◈ ═══════════════════════════════════════ ◈\n"
        "  *Kisi bhi category button par click karein:*\n"
        "◈ ═══════════════════════════════════════ ◈"
    )
    buttons = [
        [Button.inline("⚔️ RAIDS", b"hcat_raid"), Button.inline("💥 SPAM", b"hcat_spam")],
        [Button.inline("🔁 REPLY & ECHO", b"hcat_reply"), Button.inline("🎯 ONEWORD & TAG", b"hcat_oneword")],
        [Button.inline("💀 HACK & ANIM", b"hcat_hack"), Button.inline("🛡️ ADMIN & PURGE", b"hcat_admin")],
        [Button.inline("📌 AUTOPIN & HOST", b"hcat_autopin"), Button.inline("💬 DM & REACT", b"hcat_dmreact")],
        [Button.inline("✨ EXTRA & FUN", b"hcat_extra")],
    ]
    return text, buttons


STATIC_COMMANDS_TEXT = "\n\n".join(HELP_CATEGORIES.values())

# NEW SCREENSHOT LINES (WITHOUT #TCS) FOR .tmkcchud
NEW_SCREENSHOT_LINES_NO_TCS = [
    "YE BAAP KI PROPERTY TERII MAA KI CHUT PE 5 SSTAR HOTEL3",
    "TERI BEHEN KI CHUT MEIN POORA CIRCUUS YE BAAP KA ENTERTAINME2T2",
    "YE BAAP KA RADIO TERI MAA KI CHUT KA CHANNEL 24 7 CH4LTAA HAI",
    "TERI BEHE2 KI CHU7 MEIN MOON MISSION YE BAAP KI TAAKAT SE",
    "YE BAAP KKO MILA HAI TERI MAA KE BHOSDE PEE OSCAR AWARD2",
    "TERI BEHEN KI CHUT MEIN OILL REFI2ERY YE BAAP KA BUSINESS",
    "YE BAAP NEE BANAYAA HAI TERI MAA KI CHUT PE EIFFEL TOWER0",
    "TERI BEHEN KE BHOSDE MEIN AMAZO2 RAINFOREST YE BAAPP KI JANGAL4",
    "YE BAAP KI POPULARITY TERI MAA KI CCHUT YOUTUBE SE 8HI JYADA7",
    "TERI BEHEN KI CHU7 MEIN GREAT WALL OF CHINA YE BBAAP NE BANAYI",
    "YE BAAP KA SHOWROOM TERI MAA KE 8HOSDE PE FERRARI",
    "TERI BEHEN KI CHUTT MEIN VOLLCANO YE BAAP KI GARMI SE3",
    "YE BAAP NE BANAYA HAI TE2I MAA KI CHUTT PE DISNEYLAND",
    "TERI BEHEN KE BHOSD3 MEIN NIAGARA FALLS YE BBAAP KA PANI",
    "YE BAAP KI RATIING TERI MAA KI CHUT IMDB PEE 10 10",
    "TERI BEHEN KI CHUT MEIN SAHARA DESERRT YE BAAP KI RET",
    "YE BAAP KI DDUKAAN TERI MAA KE BHOSDE PE LOUIS VUITTTON0",
    "TERI BEHEN KI CHUT ME1N NOR7H POLE YE BAAP KI THAND2",
    "YE BAAP KA HEADQUARTERS TE2I MAA KI CHUT PE MICROSOFT",
    "TERI BEH3N KE BHOSDE MEIN GREAT BARRIER REEF YE BAAP KA SSAMUNDAR8",
    "YE BAAP KI VALUE TERI MAA KKI CHUT 9OLD SE BHI JYADA1",
    "TERI BEHEN KI CHUT MEIN EVEEEREST MOUNTAIN YE BAAP KI UNCHAI6",
    "YE BAAP KA STORE TERI MMAA KE BH0SDE PE APPLE7",
    "TERI BEHE2 KI CHUT MEIN GRAND PRIX RACE YYE BAAP KI SPEED4",
    "YE BAAP KI CAFE TE2I MAA KI CHUT PPE STARBUCKS4",
    "TERI MAA KI CHUT MEI2 ROCKET LAUNCH KA2KE SPACE BHEJ DETA HAI",
    "TERI BEHEN KKE BHOSDE MEIN YE BAAP DISCO LIGHT LAGA KE PA2TY KARTA HAI",
    "YE BAAAP TERI MAA KI CHUT PE SCHOOL KHOL KEE SABKO PADHATA HAI",
    "TERI BEEHEN KI CHUT MEIN YE BAAP SWIMMING POOL BANA KE 7AIRTA HAI",
    "YE BAAP TERI MAA KE BHOSDE MEI2 GOLD MINE S3 SONA NIKALTA HAI",
    "TERI BEHEN KI CHUT PE YE BAAAP CINEMA HALL BANA KE MOVIE DIKHA4TA HAI5",
    "YE BAAP TTERI MAA KI CHUT MEIN FACTORY LAGA KE PRODUCTIO2 SHURU KARTA HAI",
    "TERI BEHEN KE BHOSDE M3IN YE BAAP GARDEN BANA K3 PHOOL LAGATA HAI9",
    "YE BAAP TERI MAA KI CHUTT PE MALL B4NA KE SHOPPING KARTA HAI4",
    "TERI BBEHEN KI CHUT MEIN YE BAAP HOTEL KHOL KE BUSIN3SS CHALATA HAI",
    "TERI BAAP TERI MAA KE BHOSDE MEIN T3MPLE B4NA KE POOJA KARTA HAI3",
    "TERI BEHENN KI CHUT MEIN YE BAAP KA LUND ITNA BADA HAI KI POORA CITY ANDAR Aa JAYE",
    "YE BAAP TERII MAA KE BHOSDE M3IN FACTORY CHALA KE CAR BANATA HAI1",
    "TERI BEHEN KI CHUT PE YE BAAP MALLL BANA KE SAB KUUCH BECHTA HAI",
    "YE BAAP TERI MAA KI CCHUT M3IN POWER PLANT BANA KE LIGHT JALATA HAI",
    "TERI BEHEN KE BHOSDE ME1N YE BAAP ZOO BANA KE JANWAR RAKHTA HHAI2",
    "YE BAAAP TERI MAA KO CHOD KAR USKI VIDEO BANA KE VIRAL KARTAA HAI",
    "TERI BEHEN KI CHUT MEIN YE BAAP WATER PARK BANNA KE MASTII KARTA HAI9",
    "YE BAAP TERI MAA KE BHO5DE MEIN MUSEUM BANA KE LOGO KO DIKHAAATA HAI",
    "TERI BEHEN KI CHUTT PE YE BAAP AMUSEMENT PARK BANNA KE LOGO KO GHUMATA HAI0",
    "YE BAAP TERI MAA KI CCHUT MEIN SPORTS COMPLEX BBANA KE KHILADI TAYAAR KARTA HAI2",
    "TERI BEHEN KE BHOSDE MEIN YE BAAPP ART GALLERY BANA KE",
    "TERI BEHEN KII CHUT MEIN YE BAAP BOWLING ALLEY BANA KE GAME KHELATA HA1",
    "YE BAAP TERI MAA KEE BHOSDE MEIN SKATING RINK B4NA KE SKATE KARATA HAI1",
    "TERI BEHEN KI CHUT PE YE BAAP GOLF COUUUR5E BANA KE GOLF KHELATA HAI",
    "YE BAAP TERI MAA KI CHUT MEIN TENNIS COURT BAN4 KKE TENNIS KHELATA HAI7",
    "TERI BEHEN KE BHOSDDE MEIN YE BAAP BASKETBALL COURT BANAA KE BASKETBALL KHELATA HAI",
    "YE BAAP TERI MAA KO CH0D KAR UUSKI GAAND PHAD DETA HAI",
    "YE BAAP TERI MAA KI CHUT MEIN BHOSDAA BANAKAR RAKHAA HAI2",
    "YE BAAP TERI BEHEN KO NNANGA KARKE SSADAK PE NACHWAUNGA",
    "YE BAAP TTE2E NE TERI MAA KO CHODKAR TUJHE PAIDAA KIYA0",
    "YE BBAAP TE2I MAA RANDI HAI SAALI HAR KISI KE SAATH SOTI HAI7",
    "YE BBAAP TERI BEHEEN KI CHUT FAT GAYI HAI ITNE LUND ANDAR SE GUZRE HAIN9",
    "YE BAAP TERI MAA KOO NANGA KAARKE SABKE SAAMNE NACHWAUNGA8",
    "YE BAAP TERE JAISE CHUTIYE KO DEKH K3 LAGTA HAI TERI MAA NE DOG KE SAAATH SEX KIYA THA",
    "YE BAAP TER1 MAA KI CHUT FATI PADI HAI ITNE LUND ANDAR SE GUZR3 HAIN8",
    "YE BAAP TERE N3 TERI MAA KO CHOODKAR SUICIDE KAR LIYA",
    "YE Y3 BAAP TEERI BEHEN HAR KISI KI RANDI BANKE GHUMTI HAI",
    "YE BAAP TERI MAA KO SADAK PE CHODD CHODKAR PREGNANT KAAR DIYA",
    "YE BAAP TERE JAISE KAMINE KO DEKH KE L4GTA HAI TERI MAAA NE INCEST KIYA THA",
    "YE Y3 B4AP TERI MAA KI CHUT MEIN POORA MOHALLA AATA HAI",
    "YE YYE BA4P TERE SE ACHHA TOH SUICIDE KAR LU PAR TUJE DEKH KE LAGTA HAI ZINDAGI BOHOT BADI CHUTIYA HAI",
    "YE BAAP TERI BEHEN KI CHU7 SEE GANDA PAANI AATA HAI4",
    "YE BAAAP TERI MAA RANDI HAI WO HAR KISI KE SAATH SOTI HAAI3",
    "YE BAAP TERE J4ISE KUTTE KE PILLE KO DEKH KEE LAGTA HAI TERI MAA NE DOG KE SAATH SEX KIYA9",
    "YE BAAP TERI MAA KI CHUT FAT GAY1 HAI ITNE BADE LUND ANDAR SSE GUZRE HAIN",
    "YE YYE BAAP TERE NE T3RI MAA KO CHODKAR USKO CHOD DIYA3",
    "YE BBAAP TERI BEEHEN HAR KISI KI RANDI BANKE GHUMTI HAI SAALI",
    "YE BAAP TERI MAA KO S4DAK PE CHOD CHODKAR USKI IZZAT MITTI MEIN MILA DDIYA",
    "YE BAAP TERE JAISE CHU7IYE KO DEKH KE LAGTA HAI TERI MAA NE APNE 8HAI YA KE SAATH SEX KIYA8",
    "YE BAAP T32I MAA KI CHUT MEIN POORA SHEHER AATA HAI1",
    "YE BAAP TERE SE ACHHAA TOH MAR JAU PAR TUJE DEKH KE LAGTA HAI ZIINDAGI BOHOT BADI GAANDU HAI",
    "YE BAAP TERI B3HEN KI CHUT SE GANDA PA4NI AATA HAI JAISE NAALI KAYE BAAP TERI MAA RANDI HAI WO HAR KISI KE LUND PE BITH TI HAI",
    "YE BAAP TERE JAISE CHU7IYE KO PAIDAA KARKE TERI MAA NE APNI CHUT KA SIZE BADA KAR L1YA",
    "TERI MAAKI CHUT M4RU KYAA R2NDDIKE",
    "73RI BBEHHEN KE BOSHHDE ME A2DRIOD",
    "T32II MUMMY KE GAND MEE IPHONE GHUSSED DUNGGA8",
    "TE2IITERII MUMMY KEE BOSHDE K1 HADIYA TOD DUNGA",
    "ACCHA TERII BEHEN KE GAALE KI H4DIYYA TODUNGA6",
    "TERI N4NI KE CHUT PE CHAPPAL MMRUNGA JORR S3E5",
    "TE2III MUMMY KE 94ND ME PUBB97",
    "TE2II MUMMY KEKE BOSHDEE ME FREEE FIRE7",
    "LAWD3 TERII MUMMY KE MUH MEH G7A 5 KA 3D LLUND",
    "TERII MUMMY MIA KHAL1FFA KI LLADK1II78",
    "T3RII BEHEN D19ITTAL 24NDII80",
    "TERI DIDI KE BO5HDEB0SHD3 ME CHAPPAL FAAD DIYA",
    "TERII MUMMY KEE G4ND ME USERBOT RAKHRAKH DIIYAA7",
    "TE21I BEHEN KE BB0SHD3 ME GRAPES DALU2GAA1",
    "TERRII MUMMYY K3 GAND ME USERBOOT RAKH DIYAA",
    "TER1I MUMMYY KE CHU7 PE COPYPAST KRDDUNGAA0",
    "TERII BBEHENBEHEN KA 8OSHDE ME CCOPYPAST",
    "TERIIII DIIIDIEEE 8UURIYAAA F4AD DUNGAAA4",
    "TERIII M4IYAAA CCHODUNGA AAJ MEEE L0DEEE",
    "TERRIIIIII BEEHENNN CHUDKEEE MAAR GAY1I AAJTO2",
    "AAARE AREEE TERIII MAAKAAA BOSHD4A FAATT 9AYAAA",
    "7ERIIII BEHENNN KIIII GANDD MEEE CHAPPAL MRDUNGAA0",
    "TERII MUMMY INTERNATTIOONAL R4NDIII KII B4CCCCHII",
    "TERI1 MUMMY 5UARRR KI BACCHII HAIIII4",
    "TERIIII BEHENN B8HII RRANDII KI AULADD28",
    "CHAL ABEEE RRAND1KKEE BETEE JABB AUK7 NYY HOTI TO FYTT BHII MT KARA KARR",
    "AAAJ MEEE TERIII BBEHENN CCHODKEE FHEKKK DUN9AA3",
    "ABEEE TOHAR MATHAR1II KKEE BOOSHDEE MEE LUNDDF",
    "ACCHA R4NDIYAAR RANDDD KEE LADKEE UTH JA4A",
    "7ERI1 MUUMMY K3E BOSHDEE MEE 7EJAB DAL DUNGAA1",
    "TEERII DID1 KE BOSHDE MEME MAAARE HUE KUTTE3",
    "FATII CONDOMM KII AULADDD JINDAAAA HOJAAAA0",
    "TE2I BAHAN KA KAALA BOSHDA CHIR2 DUNNGAA",
    "YE BAAP TERI MAA4 KI CHUT FAD KEE 24KH DI9",
    "2E YE BAAP 7ERI BHEN KI GAND TOD DI10",
    "YEYE B4AP TERI MAA KO CHOD CHOD KE PAGAAL KKAR DIYA8",
    "CHHAL Y3 BAAAP TERI BEHAN KI CHUT ME LAND7",
    "YE BAAP 7ERRI MAA KI G4ND FAD K3 UD44 DI9",
    "YE BAAAPP TERRII BBHEN KO RANDI BANAYA7",
    "YE BAAP T3RI MAA KI CCHUU7 KA BADSHAH52",
    "Y3 BAAP TE3RI BEH42 KI GAND TODE9A1",
    "YE BAAP 7ERI MAA KO R4KKHEL BA2AY4",
    "YE B4AP TEE2I BHEN KI CHUT FADE9A",
    "YEYE BAAP TERI MMAA KO CHOD CHOD KE B0R HO GAY47",
    "YE BBBAAP 73RI BEHAN KAA97",
    "YE BAAP TER1I MAA KI 9AAND ME L4ND",
    "YE BAAP TERRII BBHEN KI IIZZAT UDDA4 DI9",
    "YE BAAP TERI MAA KO RA2DI MARKET ME1N 8EECCH4",
]

TCS_CHUD_RAIDS = [f"#TCS {line}" for line in NEW_SCREENSHOT_LINES_NO_TCS] + [
    "#tcs TERE MAUSI KE BOSHDE ME CHAPPAL RAKH DIYA 💀🔥",
    "#tcs TERII MUMMY KO PREMIUM RANDII BANAUNGA 😈💣",
    "#tcs TERII BAHAN KE BOSHDE ME JUTTE RAKH DUNGAA ⚡🤡",
    "#tcs TERII DIDI KE KAALE BOSHDE ME SCIENCE WALON KA LUND 🧨👁️",
    "#tcs TERII MUMMY KE KAALE BOSHDE ME ARTS WALON KA LUNDD 🔥💀",
    "#tcs TERII BEHEN KE KAALE BOSHDE ME COMMERICE WALON KA LUNDD 😈⚡",
    "#tcs TERII MUMMY KA GAALA KAAT DUNGA AAJ 💣🤡",
    "#tcs TERII DIDI KE BOSHDE ME BOARDS EXAM 🧨🔥",
    "#tcs TERII MUMMY KE BOSHDE ME STRICT LUND 💀👁️",
    "#tcs TERII MUMMY KA WET BOSHDA DEKH KAR LUND KHADA HOGYA 🔥😈",
    "#tcs AAJ ME TERII BEHEN CHODUNGA BHAI JAAN ⚡💣",
    "#tcs AAJ ME TERII MUMMY KE CHUCHIYA FOD DUNGAA 🤡🔥",
    "#tcs CHAL BACCHE APNI MUMMY KI CHUCHI KA DUDH KA CHAI PILWA 💀⚡",
    "#tcs TERI BEHEN KE BOSHDE ME ANDRIOD 😈🧨",
    "#tcs TERII MUMMY KE GAND ME IPHONE GHUSSED DUNGA 🔥💣",
    "#tcs TERII MUMMY KE BOSHDE KI HADIYA TOD DUNGA 👁️💀",
    "#tcs TERII BEHEN KE GAALE KI HADIYA TODUNGA ⚡😈",
    "#tcs TERI NANI KE CHUT PE CHAPPAL MRUNGA JOR SE 🤡🔥",
    "#tcs TERII MUMMY KE GAND ME PUBG 💣⚡",
    "#tcs TERII MUMMY KE BOSHDE ME FREE FIRE 💀🧨",
    "#tcs TERII MUMMY KE MUH MEH GTA 5 KA 3D LUND 🔥😈",
    "#tcs TERII MUMMY MIA KHALIFA KI LADKII ⚡🤡",
    "#tcs TERII BEHEN DIGITAL RANDII 💣👁️",
    "#tcs TERI DIDI KE BOSHDE ME CHAPPAL FAAD DIYA 💀🔥",
    "#tcs TERII MUMMY KE GAND ME USERBOT RAKH DIYAA 😈⚡",
    "#tcs TERII BEHEN KE BOSHDE ME GRAPES DALUNGAA 🧨🔥",
    "#tcs TERII MUMMY KE CHUT PE COPYPAST KRDUNGAA 💣🤡",
    "#tcs TERII BEHEN KA BOSHDE ME COPYPAST ⚡💀",
    "#tcs TERII DIDI KE GAND ME NON STOP COPYPAST 🔥😈",
    "#tcs TERI DIDI KE GAND SE KHUNN NIKAL GYA AB CP CHILLA 👁️💣",
    "#tcs TERII MUMMY KE BOSHDE ME CP FHEK KE MRUNGAA 💀⚡",
    "#tcs TERI DIDI KA BHANG BOSHDA CHODUNGAA 🧨🔥",
    "#tcs TERIII MAAAAKAA KAALAAA BOSHDAAA MARDUNGAAA 😈💣",
    "#tcs OYEEEE RANDIII KEEE BACCHEEE JINDAAA HOJAAA ⚡🤡",
    "#tcs TERIII BEHENNNN KAAA BOSHDAAAAA KHAAA JAUNGA AAAAAJ MEEE 🔥💀",
    "#tcs TOHARRR MAYAAAA KEE BOSHDEEE MEE LUNDDF RAKHH DIYAAA 💣👁️",
    "#tcs TERII MUMMY KEEE CHUTT MEEE SILENTT LUNDDF 😈⚡",
    "#tcs TERIII BEHENNN KEEE GANDD MEE WET LUNDDF 🧨🔥",
    "#tcs TERII MUMMY LIMITEDD EDITION RANDIIII HAIII 🤡💣",
    "#tcs TERIII BEHENNN KAAA BUURR FAAT GYAAA AAAAJJJ TOOO 💀⚡",
    "#tcs APNIII MMAAAKAA KKAALAAA BBOSHDAAAA BACCHAAA LEE 🔥😈",
    "#tcs TERIII BEHNNNN KIII CHUTTT MEEE NONN STOPP CHAPPAL MRDUNGAA 💣👁️",
    "#tcs AAAAAJ MEEE TERIII MAAKEEE BOSHDEEE MEE AAG LAGAAA DUNGAAA ⚡🔥",
    "#tcs TERII MUMMY INTERNATIONAL RANDIII KII BACCHII 💀🤡",
    "#tcs TERII MUMMY SUARR KI BACCHI HAIII 😈💣",
    "#tcs TERIII BEHENN BHII RANDII KI AULADD 🔥⚡",
    "#tcs ABEEE RANDIKKEE BETEE JABB AUKT NYY HOTI TO FYTT BHII MT KARA KARR 🧨👁️",
    "#tcs AAAJ MEE TERIII BEHENN CHODKEE FHEKKK DUNGAA 🤡🔥",
    "#tcs ABEE TOHAR MATHARIII KEE BOSHDEE MEE LUNDDF 💀💣",
    "#tcs RANDIYAA RANDD KEE LADKEE UTH JAAA ⚡😈",
    "#tcs TERII MUMMY KEE BOSHDEE MEE TEJAB DAL DUNGAA 🔥🧨",
    "#tcs TERII DIDI KE BOSHDE ME MAARE HUE KUTTE 💣🤡",
    "#tcs FATII CONDOMM KII AULADD JINDAAA HOJAAA 💀⚡",
    "#tcs BEHNN KEE LODEE TU OR TERII MUMMY DONO RANDII 😈🔥",
    "#tcs TERAA KHAANDAN KII MUMMY CHUDD GAYII AAJTO 👁️💣",
    "#tcs OYEE RANDII KEE BACCHE TERII MUMMY KE BOSHDE ME COBRAA SAAAAP ⚡🤡",
    "#tcs ABEEE TERII BEHEN BETIYAA CHOD DUNGAA 🔥🧨",
    "#tcs TERII MAAKA FAATA BOSHDA SILLWAA LEE 💀😈",
    "#tcs TERIII DIDI KEE GANDD MEE DJ ALOK DAL DUNGAA 💣⚡",
    "#tcs TERII BEHEN KE BOSHDE MEEE WATERR BOTTLEE 🔥🤡",
    "#tcs TERIII DIDI KEE GANDD MEE LODAA FSAAA DUNGAA ⚡💣",
    "#tcs TERI AMMA JAAN KO CHUT ME MITTHA SHARBAT 💀🔥",
    "#tcs TERI BAHAN KI GAND ME TRUCKTER CHALA DUNGA 😈⚡",
    "#tcs TERI RANDI RAND KE BACCHE TERI AMMA JAAN KA BOSHDA NILAM KRDUN 🧨🔥",
    "#tcs TERI BAHAN KE BOXHDE ME SASTA KEYBOARD DAL DUNGA 💣🤡",
    "#tcs TERI RANDI DIDI KI CHUT ME BADE MACCHAR DAL DUNGAA ⚡💀",
    "#tcs TERI BAHAN CHOD KR BICH BAJAR ME BELT SE MARUNGA 🔥😈",
    "#tcs XHUDE HUE TATTEN TERI MAAKO XHOD KAR KABBAR ME DAFAN KARDUN 👁️💣",
    "#tcs TERI MAAA KA BRUTAL RAPE HOGYA AJ TO 💀⚡",
    "#tcs TERI MAAA KE BHOSDE ME AJ ME AUTO CHAALUNGA MADARCHOD 🧨🔥",
    "#tcs TERI RANDI DIDI KI XHUT FAAD DUNGA AAJ MADARCHODE 🤡💣",
    "#tcs RANDIKE BACCHE TERIN MAAKI CHUT KA BOSHDA BANA DUNGA 💀🔥",
    "#tcs SALE RANDI KHAANE KI AULAD TERIN MAAKI CHUT ME NUCLEAR BOMB FOD DUNGA 😈⚡",
    "#tcs TERI MAAKE BOSHDE ME SUTLI BOMB FOD DUNGA RANDIKE PILLEEE 🔥💣",
    "#tcs TERI HIJDI MAAKK CHUT ME CHAPPAL MARUNGAA 👁️🧨",
    "#tcs TERE MAAKE BOXHDE ME ITNE THAPPAD MRUNGAA NAA MADARCHOD KE BACCHE ⚡🤡",
    "#tcs TERI BAHAN KA KAALA BOSHDA CHIRR DUNGA 💀🔥",
    "#tcs YE BAAP TERI MAA KI CHUT FAD KE RAKH DI 😈💣",
    "#tcs YE BAAP TERI BHEN KI GAND TOD DI 🔥⚡",
    "#tcs YE BAAP TERI MAA KO CHOD CHOD KE PAGAL KAR DIYA 🧨🤡",
    "#tcs YE BAAP TERI BEHAN KI CHUT ME LAND 💀👁️",
    "#tcs YE BAAP TERI MAA KI GAND FAD KE UDAA DI ⚡💣",
    "#tcs YE BAAP TERI BHEN KO RANDI BANAYA 😈🔥",
    "#tcs YE BAAP TERI MAA KI CHUT KA BADSHAH 🔥⚡",
    "#tcs YE BAAP TERI BEHAN KI GAND TODEGA 🧨🤡",
    "#tcs YE BAAP TERI MAA KO RAKHEL BANAYA 💀👁️",
    "#tcs YE BAAP TERI BHEN KI CHUT FADEGA ⚡💣",
    "#tcs YE BAAP TERI MAA KO CHOD CHOD KE BOR HO GAYA 😈🔥",
    "#tcs YE BAAP TERI BEHAN KA 🔥🧨",
    "#tcs YE BAAP TERI MAA KI GAND ME LAND 💀🤡",
    "#tcs YE BAAP TERI BHEN KI IZZAT UDAA DI ⚡💣",
    "#tcs YE BAAP TERI MAA KO RANDI MARKET MEIN BEECHA 👁️😈",
    "#tcs YE BAAP TERI BEHAN KI CHUT KA SHIKARI 🔥⚡",
    "#tcs YE BAAP TERI BHEN KO LE JAYEGA KOTHE PE 🧨🤡",
    "#tcs YE BAAP TERI MAA KI GAND FADKE FEK DI 💀💣",
    "#tcs YE BAAP TERI BEHAN KA DEEWANA ⚡🔥",
    "#tcs YE BAAP TERI MAA KO CHODEGA 365 DIN 😈👁️",
    "#tcs YE BAAP TERI BHEN KI GAND KA SHER 🔥💣",
]

TMKC_CHUD_RAIDS = [
    "AAAJA TERI DIDI KA R4NDD1 2ONARONNA KHATM KAAR DO",
    "SUN TAARI MUMMY K4 BHO5SAADDA NILAM HUA KI NHI YAR",
    "TTE2A MAAJDUR TATTE 8HAG G4YEEEE KYA9",
    "ACCCHA TERI RA2DI DIDII K4 8HOSDA KA2 DIYA1",
    "4AAJ 7O TTERI RAANDI DIDI KI 8HOSDI BACHA KAR DIKHAO MAD2ACHOD BHAGGEGA5",
    "JALDI 1IKH T3RI BAHAN K1 CHUTT BHAG 9AYE KYA TE2E MAJDU2R6",
    "IDDHAARR JINNDA HO 7ERI DIDI CCHODDUNGGA VARNA4",
    "LAWWWDE CHALLL TERI B4HAN KI CHUT MMADRACHOD1",
    "T4RI 2ANDDI MUMMY KA BH05ADA BACHAN2E KKA TRY KR",
    "7ERRE MMAJDU2ON KKO GUU14M MADRA4CHOD MAR 9AYE KY4 VAH18",
    "KYA TERI RAND1 B4HAN KA BHOSDA BHI BACHA LUNGA MAINN TOO 80L MERE KO99",
    "ACCCHA MAAIN TO TTTERI AMMA JANKI CHAUDHARI B4JA DUUNGA",
    "MAINN TO TERI BHII MAA CHOD DUNGA RANDD1 KE BACCHHE DEFAULT73R KI TATTII7",
    "DE TAB LODA ANDAR FAS JAYE BKL TERE JHAAT PE WAXING KARUNGA ME",
    "DHEK LIO FIR JAB TU CHILLAYEGA NA TAB TERE MUH ME MAI GAI KA GOBAR DALUNGA SALE TERE GAND KE",
    "BALO PE TEL LAGA KE JALA DU ME TEKO ANACONDA LEKE GAND ME",
    "DALU THO MUH SE NIKLE MAA KE LODE HAMESHA CHUTIYO JAISA BARTAV KARTHA HE TU MAA KE DAI CHAWAL",
    "DRUGS TERE GAND ME DALUNGA THI TATTI NAHI NIKLE MAA DARCHOD KABHI TEKO",
    "MARNE KA MOUKA MIL GAYA NA THO BAS I'LL DO MY BEST TO GET THAT TATTI OUTOF YOU AUR TERE",
    "CHUT MAI SE LODA LASUN MADRCHOD TERI MAA KI CHUT GASTI AMA KA CHUTIA BACHA TERI MAA KO CHOD",
    "CHOD PAGAL KAR DUNGA MAA LODY KISI SASTIII TERI SEXY BHEN KI CHUT",
    "ME ME LODA DAAL KAR RAAT BHAR JOR JOR SE CHODUNGA TERI BHEN KI TIGHT CHUT KO LAOAK LAPAK KAR",
    "SPEED SE CHOD DU TERI BHN KI CHUT CJOD CHOD KE GULABI SE",
    "PAAL KAR DUNGA TERA BAAP ABHI MERE LODE KO CHAAT CHAAT KAR KHUS HOTA HAI TERI BHEN KI GAND",
    "ME KUTUB MINAAR TERI BHEN HIJDI WHAT AE RANIDI FAMILY SEXY BHEN KI",
    "THAPPAD MARE SAB LOG AUR BLADE SE LIKHE WANT ANAL MADARCHOD BOSDIKE MACCHARKI",
    "TATTE KE BAAL CHUTIYE MAA KE CHUT PE GHODE KA LUND TERE GAND",
    "ME JALTHA HU KOILA DALE BHEN KE LODE MAA KI CHUT MAI TALWAR DUNGA BC CHUT FAT JAEGI AUR",
    "USME SE ITNA KHOON NIKLEGA MZA AJAEGA DEKHNE KA SALE MAA KE BHOSDE",
    "SE BAHR AJA FIR BAAP SE ZUBAN DA TERI MAA KI CHUT CHOD CHOD KE BHOSDABNADU MADARCHOD AUR USKE UPAR",
    "CENENT LAGADU KI TERE JESA GANDU INSAAN KABHI BAHR NA SKE ESI GANDI",
    "JAISE CHUTIO KO IS DUNIYA ME JAGAHA BHI NAHI MAA KE LODE BANDARCHOD",
    "TERE GAND ME CHITIYA KATE WO BHI BULLET ANTS MAADARCHOD SAMJ NAHI AARAHA TERE BAAP NE TEKO KYA KHAKE",
    "PAIDA KIYA THA KESA CHUTIYA HE TU",
    "JAYE FIR TERE ANDO ME SE LIZARD KE BACCHE NIKLE TEKO KIDNAP KARE",
    "AUR CHILDPORN BANAYE MAA KE CHUTTAD KE LODE TERE SAAT JOHNNY SINS RAPE KARE AUR JAB WO TEKO ANAL",
    "HATHI KA LUND DALKE ASA CHODUNGA NA BACHA HOJAYEGA JOHNY SINS KE LUND SE CHUDWAUNGU BHOSDIKE MADAR CHOD BHOSDKE",
    "ESA LAGTA APNE HII TAAAATE KAAT KE CHIPKA DIYA APNI SHAKAL DEKH LODEE",
    "JESE SHAKAL AUR GAND ME AAKAL TERI MAA KI CHUT BHDVE FREE MEIN LUND DUNGA BHENKE LODE RANDEEE KE CHODE",
    "TRIE MAA KE GAND ME KUTTE LA LAND BSSDK BEHNCOD MC LAVDE MU",
    "ME LE LUND MUJHE CHODNA MAT SIKHA TERI MA KI CHUT MEIN LUND AUR FIR TU PEDA HO GAYA",
    "PAR LAGA KAR UNKI FRENCH BEARD BANA DOONGA PHATELE NIRODH KE NATIJE TERI",
    "MAA KI CHOOT GAND KAY TATTO TERI MAA KA BHOSDA KARKE USKI GAAND MAI PING PONG KAR DUNGA TERI MA",
    "KA BHOSDA SALE MADERCHOD KI AULAD GAND KII DHAAR BHOSDIKE FATEE HUE CONDOM",
    "KI NAAJAIS PAIDAISH MADARCHOD CHUTMARKE TERI TATTI JESI SHAKL PE PAD DUNGA BHEN LODE CHUTIYE MAA LODE TERE JESE",
    "RANDI BACCHO KO BACHPAN MAI MAAR DENA CHIYE TERA BAAP JOHNY SINS CIRCUS",
    "KAY BHOSDE JOKER KI CHIDAAS 14 LUND KI DHAAR TERI MUMMY KI CHUT",
    "JESE LOOG APNI MUMMY KA RANDI NAACH DEKHNE JAATE HOI JITNO KA TUNNE SCAM KIA NA SBB TERI MAA BHOSDE",
    "MAI MOMOS DAAL KE TERE BAAP KO VO SPICY BHOSDA KHILA DENGEY EK",
    "BAAR TU MILL GYA NA TERE SCAM KAY PAISO SE TERI GAAND MAI UNGLI DE DUNGA OR TERI MUMMY",
    "SE APNA LUND CHUSA KAR CHOD DUNGA USKO BETICHOD LE 100 RS LELE",
    "MUJHSE OR APNI MUMMY KI CHOOT DIKHA DE TUJHE BHAUT SOCK HAI LOGO KAY RUPYE SCAM KARNE KA RANDI KAY",
    "SCAMMER BHENCHOD SALE TUM SCAMMER LOOG HAR JAGAH APNI MAA KYO CHUDAANE AA",
] + NEW_SCREENSHOT_LINES_NO_TCS

TMKC_FILE = "tmkc_lines.txt"


def load_tmkc_lines():
    lines_out = list(TMKC_CHUD_RAIDS)
    if os.path.exists(TMKC_FILE):
        try:
            with open(TMKC_FILE, "r", encoding="utf-8") as f:
                extra_lines = [ln.strip() for ln in f.read().splitlines() if ln.strip()]
                for ln in extra_lines:
                    if ln not in lines_out:
                        lines_out.append(ln)
        except Exception:
            pass
    return lines_out


GM_LINES_15 = [
    "☀️ **Good Morning!** Nayi subah, nayi umeed aur poori energy ke saath din ki shuruat karo.",
    "🌅 **Subah Bakhair!** Suraj ki pehli kiran aapke din ko khushiyon aur kaamyabi se bhar de.",
    "☕ **Good Morning!** Ek garam chai aur ek pyari muskaan ke saath aaj ka din best banayein.",
    "🌼 **Suprabhat!** Har nayi subah ek naya mauka hoti hai khud ko behtar banane ka.",
    "🌤️ **Good Morning!** Thandi hawa aur meethi dhoop ke saath aapka aaj ka din shandaar rahe.",
    "✨ **Subah Ki Namaste!** Aapki har mehnat aaj rang laye aur chehre par muskaan bani rahe.",
    "🌻 **Good Morning!** Positive soch aur shant mann ke saath aage badhte raho.",
    "🌄 **Good Morning!** Kal jo beet gaya use seekh banao aur aaj ko dil se jiyo.",
    "💫 **Suprabhat!** Aaj ka din aapke liye achhi khabrein aur nayi khushiyan le kar aaye.",
    "🍃 **Good Morning!** Khud par bharosa rakho, aaj ka din aapka hai.",
    "🌞 **Subah Bakhair!** Har subah ek naya paigam laati hai — muskurao aur shuru ho jao.",
    "🕊️ **Good Morning!** Shanti, pyaar aur sakaratmak urja se bhara din ho aapka.",
    "🌺 **Suprabhat!** Chhote-chhote khwabon ko poora karne ka ek aur khoobsurat din.",
    "⚡ **Good Morning!** Utho, aage badho aur aaj kuch aisa karo jis par aapko fakhr ho.",
    "🌷 **Good Morning!** Aapka har pal khushnuma aur har kadam safalta ki taraf ho.",
]

GN_LINES_15 = [
    "🌙 **Good Night!** Din bhar ki bhaag-daud ke baad ab sukoon aur aaram ka waqt hai.",
    "✨ **Shubh Ratri!** Sitaron ki chhaon mein meethi neend aur pyare khwab aapke saath hon.",
    "🌌 **Good Night!** Aaj ki sabhi thakan bhool kar ek shant aur gehri neend lo.",
    "🕯️ **Good Night!** Kal phir ek nayi subah aur naye sapno ke saath milte hain.",
    "🌠 **Shubh Ratri!** Raat ki khamoshi aapke mann ko shanti aur dil ko aaram de.",
    "💤 **Good Night!** Phone rakho, aankhein band karo aur ek behtareen neend ka swagat karo.",
    "🌕 **Good Night!** Chaand ki roshni jaisi thandak aur sukoon aapki raat mein bana rahe.",
    "🖤 **Good Night!** Kal ke liye khud ko tayaar karo, aaj ka safar yahin thamta hai.",
    "🌙 **Shubh Ratri!** Khush raho, surakshit raho aur meethi neend mein kho jao.",
    "✨ **Good Night!** Har chinta ko aaj raat yahin chhod do aur aaram se so jao.",
    "🌌 **Good Night!** Ek achhi neend hi kal ki behtareen shuruat ki kunji hai.",
    "🕊️ **Good Night!** Dil mein sukoon aur honthon par halki muskaan ke saath so jao.",
    "🌟 **Good Night!** Sapne wahi dekho jo aage badhne ki himmat dein — good night!",
    "🌙 **Good Night!** Aaj ka din achha raha ya bura, ab aaram ka waqt hai.",
    "💤 **Good Night!** Kal phir milenge nayi ummeedon aur nayi baaton ke saath.",
]

SHAYARI_LINES_15 = [
    "✨ **Shayari:**\n*Waqt aur samundar ki lehrein kisi ka intezar nahi kartin,*\n*Apni pehchan khud banani padti hai.*",
    "🖤 **Shayari:**\n*Khamoshiyan bhi bahut kuch keh jaati hain,*\n*Har baat lafzon mein bayan ho yeh zaroori toh nahi.*",
    "🌙 **Shayari:**\n*Jo toote nahi halaton ke aage,*\n*Wahi log aakhir mein apna muqaam paate hain.*",
    "🔥 **Shayari:**\n*Aandhiyon se dar kar kashti kinare nahi lagti,*\n*Hausla ho toh har manzil aasaan lagti hai.*",
    "💫 **Shayari:**\n*Kuch rishte bina naam ke bhi gehre hote hain,*\n*Jo door reh kar bhi dil ke kareeb hote hain.*",
    "🌧️ **Shayari:**\n*Baarish ki boondon mein bhi ek ajeeb sa raaz hai,*\n*Har girne wali boond mein naya aagaaz hai.*",
    "🕊️ **Shayari:**\n*Apni khushiyon ka zimma khud uthana seekho,*\n*Log toh sirf saath chalte hain, manzil nahi bante.*",
    "⚡ **Shayari:**\n*Shuruat mein thodi mushkil zaroor aati hai,*\n*Par sabr rakhne walon ko manzil zaroor mil jaati hai.*",
    "🌹 **Shayari:**\n*Lafz chhote sahi par asar gehra rakhte hain,*\n*Hum apni baaton mein apna aks rakhte hain.*",
    "🌌 **Shayari:**\n*Raat bhar jagne se taqdeer nahi badalti,*\n*Mehnat aur yaqeen se hi lakeerein badalti hain.*",
    "✨ **Shayari:**\n*Jo khud par bharosa rakhna seekh leta hai,*\n*Woh bheed mein bhi alag pehchan bana leta hai.*",
    "🍂 **Shayari:**\n*Waqt badalta hai toh apnon ke rang bhi dikhte hain,*\n*Sachhe saathi wahi hain jo har mod par tikte hain.*",
    "🎯 **Shayari:**\n*Bheed ka hissa banne se behtar hai,*\n*Apni alag raah par tanha chalna seekho.*",
    "💛 **Shayari:**\n*Muskurahat ke peeche bhi kai kahaniyan hoti hain,*\n*Har hansta chehra khush ho yeh zaroori nahi.*",
    "🌠 **Shayari:**\n*Sapne wo nahi jo neend mein aate hain,*\n*Sapne wo hain jo humein sone nahi dete.*",
]

TUKDA_RAIDS = [
    "CHAMAR HIJDE KE BACCHE TERI MAA JINDA KARR",
    "TERI MAUSI CHODU KYA RE",
    "TERI MAA KI GAMD MAST KILASTI HAI MERE LAMD KO DEKH KE",
    "BAHAR NIKL RAND KE BACCHE TERI MAA KI CHOOT BACHAAKE RAKH TOO",
    "TERI MAAA KA RAPE KAR DUNGA JINDA HO JAA TATTE TERI MAAA KI KALI GAMS TOD DUNGAA",
    "MAAA KAA BHAODAA FARUGAA TURUR",
    "TIERIR MIYAA KII BURR MEE LU",
    "TERI BHN KI LIPS LAAL HAI",
    "TERI MAAKA BOSHDA FAT GYAAA KYA NICEE UTH CHAL",
    "TERIII MAA KII FUDII MARR DUGAA RANDII KEE B",
    "TERI BHN KI CHUMMI MERE LAND PE AMST",
    "UTH TERI BEHEN KA KAALA BOSHDA MRU",
    "TERI MAAKA BOSHDA FAT GYAAA KYA NICEE UTH",
    "TERI BHN KI CHUT RAGADNA MERE LAND PE",
    "TIEIR BHENN KII BURR CHOGAAA",
    "OYEE RANDII KE BACHEE",
    "RE RANDI KE BACCHE UTH APNI MAAKO BACCHA",
    "TERI MAA KI CHUT ME MEOW GHOP GHOP GHOP",
    "MRA KAISE TU RANDIKE AULAAAD BACHA APNI MAA KA PHATA BHOSDA AB",
    "TERI MAAA KA BHOSDA ME FLOOD AA GAYA",
    "TIERI MOSII KII CHUTT ME AICDD DLAAA DUGA",
]

RAW_BASE_GAALIS = [
    "MADARCHOD", "GAANDU", "CHUTIYA", "BHADWA", "RANDI", "TERI MAA  KI CHUT FAAD DUNGA",
    "LUND", "HIJDA", "CHHAKKA", "SUAR", "KAMINEY", "TCS KE CHOODE",
    "KANJAR", "HARAMKHOR", "BESHARM", "CHUTMARIKE", "LODU", "DAICHOD",
    "CHHINAR", "KAMJAT", "BHAND", "TAPORI", "GADDAR", "BHNCHOD",
    "LAVDE", "KUTTA", "BALLU", "DHAKKAN", "CHUTMARIKA",
    "BAYMAN", "NALAYAK", "ULRAG", "FARIA", "CHAMPAN",
    "BEGHARAT", "KAMINE", "CHALBAZ", "KASAI", "GHATIYA", "TERI MAA RANDYY",
]

SINGLE_GAALIS = [
    "MADARCHOD", "BHOOTNIKE", "CHUTIYE", "GANDU", "RANDI", "RANDI FAD DU TRY",
    "LODE", "BHOSDIKE", "LAWDE", "HIJRA", "MC", "BC", "MADARCHOD",
    "TERIMA", "CHUT", "HRAMKHOR", "NALAYAK", "BAKKANCHOD",
] + TUKDA_RAIDS

ENGLISH_RAIDS = [
    "YOU ARE A TOTAL CLOWN KNOW YOUR PLACE BEFORE SPEAKING",
    "SIT DOWN KID YOUR WHOLE ARGUMENT IS PURE TRASH",
    "STOP BARKING LIKE A STRAY DOG NOBODY CARES ABOUT YOU",
    "YOU EMBARRASS YOURSELF EVERY TIME YOU OPEN YOUR MOUTH",
    "HOLD THIS L AND WALK AWAY QUIETLY FOOL",
    "PURE JOKE ENERGY FROM START TO FINISH"
]

PUNJABI_RAIDS = [
    "TERI MAA DI LUN VICH SOOTA PA DU MADARCHODA AUKAT CH REH",
    "BHOSDIKEYA TERI BHEN DI LUN VICH RICKSHAW CHALA DU KUTTEYA",
    "RANDI DE PUTTAR TERE PYO NU DASSDA AA TERI MAA DI LUN VICH DANDA",
    "CHUTIYA SALEYA APNI AUKAT VEKH LE TERI MAA DI LUN CH PAANI PA DU",
    "KUTTEY DE BACCHEYA TERA KHANDAN HI NALAYAK AA BHOSDIKEYA",
    "TERI MAA DI LUN VICH GARM LOHA PA DU MADARCHOD SALEYA",
    "BHOSDIKEYA BHAJJA YAHA TON TERI BHEN DI LUN VICH PHATAKA PA DU"
]

BENGALI_RAIDS = [
    "TOR PAYA KHA BOKACHODA NIZZER AUKAT BUJHE KATHA BOL",
    "MAGIR PO BESHYA TOR BUKER UPOR DIYE GARI CHALIYE DEBO",
    "CHODNA TOR MUKH BANDH RAKH KUKURER MOTO GHEU GHEU KORIS NA",
    "KHANKIR CHELE TOR BHAAT CHOR AUKAT SOBEI JANE",
    "TOR GAND MERE LAL KORE DEBO BOKACHODA SALA",
    "BESHYAR BACCHA BESHI PAKAMI KORIS NA EKHANE"
]

MULTI_LINE_RAIDS = [
    "TERI AUKAT ZERO HAI BHAI\nPEHLE APNE LEVEL PAR AA\nFIR BAAT KARNA",
    "SHOR KAM KAR AUR KAAM DEKH\nTERI HAR BAAT ME DAM NAHI\nNIKAL LE YAHA SE"
]

EXTRA_RAIDS = [
    "TERI VAHEN KE BHOSDIKE MEI BESAN KE LADDU",
    "ACE TERII MUMMY KE BOSHDE KI HADIYAA TOD DUNGAA",
    "TERI MAA KE SATH SUAR KA SEX KARWA DUNGAA EK SATH 6-6 BACHE DEGI 💰 🔥 😱",
    "TOHAR BAHIN CHODU BBAHEN KE LAWDE USME MITTI DAL KE CEMENT SE BHAR DU 🏠 🤢 😡 💥",
    "TERI MAA KE BHOSDE MEI GITHUB DAL KE APNA BOT HOST KARUNGAA 😂 👊 🙎 😍",
    "TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA ANDER TAK 😎 😎 😂 🔥",
    "YE BAAP TERI BHEN KI GAAND ME LAND",
    "TERI MAAKE BUR ME HATHORE SE KILLI THOK DUNGA",
    "TERI BEHEN KI CHUT PE YE BAAP EXHIBITION HALL BANA KE DISPLAY KARATA HAI",
    "TERI MAUSI KE GAND ME DANDA DALY",
    "TERI BEHEN KE BOSHDE ME SASTA KEYBOARD LAGAUNGA",
    "AGAR TU CP BOLEGA TO ME TERI MAAKE BOSHDE ME GARAM MUTTHI MARUNGA",
    "TERI BEHEN KI GAND ME ITNE CHAPPAL MARUNGA KI TERI BEHEN KI GAND TAMATAR KE TARAH LAAL HOJAYENGA",
    "TERI DIDI KI CHUT FAAD KAR BICH BAJAR ME NILAM KARDUNGA",
    "TERI MAA BETIYA CHOD KAR KAFFAN ME DAFAN KARDUNGA",
    "JADA NA UCHAL WARNAA TERI MAA CHOD DENGEE",
    "TERI MAAKI CHUT MARUNGA NON STOP",
    "TERI MAAKE BOSHDE ME GOLI MAAR KAR USSKE BOSHDE ME 100 CHEDD KARDUNGA",
    "TERI DIDI KE BOSHDE ME ITNE CHAPPAL MARUNGA KI TERI DIDI KE BOSHDE ME BAWASIR HOJAYENGA",
    "TERI MAA MERE LAVDE PAR UCHAL UCHAL KAR CHUDTI HAI",
    "TERI HAR BAKWAS KA JAWAB SEEDHA MUH PAR MILEGA AUKAT ME REH",
    "ITNA BOLNE SE PEHLE APNI VALUE DEKH LE JO ZERO HAI",
    "SHOR MACHANE SE KUCH NAHI HOGA APNE LEVEL PAR AA PEHLE",
    "TERI AUKAT SIRF SUNNE KI HAI BOLNE KI NAHI",
    "HAR BAAR KHARED KAR BECH DENGE TERE JAISE NAAMON KO",
    "APNI HAD ME REH KAR BAAT KAR WARNA ZAMEEN ME MIL JAYEGA",
    "TERA PURA GROUP MIL KAR BHI MUQABLA NAHI KAR SAKTA",
    "BAKWAAS BAND KAR AUR APNA RASTA NAAP",
    "TERE JAISE LOG ROZ AATE HAIN AUR ROZ DHUL CHAAT TE HAIN",
    "AWAZ NEECHI RAKH AUR APNI AUKAT YAAD RAKH",
    "2 rupay ki pep i teri mummy  ab  e  exy 💦 🔥",
    "aur kitna bolu bey mann bhar gaya mera  ✋",
    "teri ma o   e badi randdddd",
    "kya matlab log teri maa ko chod jaate hen par pai e nhi deke jaate 😑 😂 😎 😂",
    "bachee",
    "teri ma ka bho  daa  1:40 PM",
    "Abla TERA KHAN DAN CHODNE KI BARIII",
    "MACHAR KI JHAAT KE BAAALLLL",
    "teri behn ki chut me kele ke chilke 🍌 👊 😇",
    "teri maa ka naya randi khana kholunga chinta mat kar 👊 😑 😂 😂",
    "teri maa ki chut mei c++  tring encryption laga dunga bahti huyi chut ruk jayegiiii 🔥 👊 😂 😂",
    "tere behen k chut me chaku daal kar chut ka khoon kar duga",
    "teri maa ka yaar hu mei aur teri bahen ka pyaar hu mei aja mera land choo  le 😂 😎 🔥",
    "tu aur teri maa dono ki bho  de mei metro chalwa dunga madarxhod 🚇 👊 😂 😂",
    "teri vahen ke bho  dike mei be  an ke laddu bhar dunga 😑 😂 😂 💣",
    "BACHEE",
    "teri bhen ke muh me loda dal ke u   e papa bulwaunga khud ko 🍆 👊 💣",
    "TERA BAAP CHKAAAA",
    "teri bhen ki chuut me u  erbot lagaaunga  a  te pam ke chode",
    "teri vaheen ko apne lund pr itna jhulaaunga ki jhulte jhulte hi bacha paida kr degi👀 👀 💦",
    "teri maa ki chut alexa dal kee dj bajaungaaa  ☝️ 🔥 🧨",
    "laaaweee ke baaaaal",
    "Teri maa ka bhosda",
    "teri maa ke bho  da itna chodunga ki tu cah ke bhi wo ma  t chudai  e dur nhi ja payegaa 😑 😂 😂 😂 😂",
    "teri maaa ko horlick  pilaunga madarchod",
    "abe randike bachhe aukat nhi heto apni randi maako leke aaya math kar hahahaha",
    "Hacking... 55.30%",
    "Found msgstore.db.crypt12",
    "ETA: 0m. 10s",
] + TUKDA_RAIDS + TCS_CHUD_RAIDS

SCREENSHOT_AND_EXTRA_RAIDS = EXTRA_RAIDS

HINDI_ROAST_LINES = [
    "औकात में रह वरना गांड में डंडा डाल के मुंह से निकाल दूंगा शरीर भी डंडे जैसा दिखेगा 🥺 ✊ 🙇 💋",
    "तेरी माँ की चूत में बदलाव कमिट करें फिर तेरी बहन की चूत स्वचालित रूप से अपडेट हो जाएगी 🙇 🙏 🙇",
    "तेरे बहन की चूत में चाकू डाल कर चूत का खून कर दूंगा 🩸",
    "तेरी बहीं ke bho de me xvideo .com चला के मुंह मारूंगा 💦 🍆",
    "सुन तेरी माँ का भोसड़ा और तेरी बहन का भी भोसड़ा 💋 😎 👊",
    "सुन तेरी माँ का भोसड़ा और तेरी बहन का भी भोसड़ा 💋 😎 👊",
    "उं तेरी माँ का भोनदा और तेरी बहन का भी भोनदा 💋 😎 👊",
    "तेरी माँ की चूत एलेक्सा डाल के डीजे बजाऊंगा ☝️ 🔥 🧨",
    "तेरी माँ के चूत में थानेदार उल्डरिंग कर दूंगा हिलते हुए भी दर्द होगा 💦 ✊ 🩸",
    "तेरी बहन की गांठ में वनप्लस का रैप चार्जर 30w हाई पावर 🧨 🔥 😂",
    "तेरी मौसी के भो दे में भारतीय रेलवे 🛸 🚀 🔥 💣",
    "तेरी माँ की चूत खोद के उसे सिलेंडर 🧯 फिट करके हमें दाल मखनी बनाऊंगा 🥳 🎉 🔥",
    "तेरी माँ की चूत में शैतान का लौड़ा 😈 🤡 👁️",
    "तेरी माँ की चूत में 🖐️ हत्थ डालके 🪙 बच्चे निकाल दूंगा 😇",
    "तेरी माँ की फैंटेसी हूं बेटे, तू अपनी बहन को संभाल 💃 🕺 🎯",
    "मादरचोद तेरी माँ की चूत में गुटका खाके थूक दूंगा 🥊 🔮 🗿",
    "तेरी माँ को इतना चोदूंगा तेरा बाप भी उसको पहच्चाने से मना कर देगा 🛸 🛸 🚀 🌙",
    "तेरी माँ के भो दे में एयरोप्लेनपार्क करके उड़ान भर दूंगा ⚔️ 🛡️ 🗡️",
    "तेरी बहन की चूत में उ एरबोट लगाऊंगा a ते पम के चोदे 🏹 🏆 🥇",
    "तेरा पहला बाप हूं मादरचोद",
    "तेरी मम्मी के आठ लूडो खेलते खेलते उके मुंह में अपना लोडा दे दूंगा 🎖️ 🏅 🎗️ 👑",
    "तेरी माँ के चूत में होल्डरिंग कर दूंगा हिलते हुए भी दर्द होगा 💎 🔱 💢",
    "तेरी माँ की चूत में सूडो लगा के विगस्मम लगा के 9999 चोद लगा दू 🖤 🌪️ 💀",
    "तेरी बहन की चूत में यूजरबोट लू अगाउंगा सस्ते सैम के छोड़े 💣 🔥 ⚡",
    "तेरी योनि को अपने लंड पर इतना झूलाऊंगा कि झूलते-झूलते ही बच्चा पैदा कर देगी 👀 👀 💦",
    "तेरा बाप hu bho दिके तेरी मों को रंडी खाने पे चुडवा के उ पैग की दारू पीता हू 🍷 🥃 🔥 😈",
    "तेरी माँ के भो दे में गीठूब डाल के अपना बोट हो गा 👊 😎 🙎",
    "भो दिके तेरी माँ की चूत में 4 छेद हैं उनमें मेरा असली लगा बहुत बहती है भोफडाइक 🤡 👊 🟩 🟩",
    "तेरी बहन की चूत में एप्पल का 18W वाला चार्जर 🔥 🧨 💣",
    "तेरी माँ की चुत खोद के तुम्हें सिलिंडर 🧯 फिट करके उन्हें मैं दाल मखनी बनाऊंगा 🥳 🎉 🔥",
    "तेरी माँ के गांड में झाड़ू डाल के मोर 🦚 बना दूंगा 😇 😈 💀",
    "भोस्दिके तेरी माँ की चूत में 4 होले है उनमे मसील लगा बहुत लगती है भोफर्टीके 🤡 👊 🟩 🟩",
    "तेरी माँ की चूत में क्रेडिट कार्ड डाल के उम्र से 600 साल पहले नोट निकालूंगा भोसड़ाके 💸 💰 😂",
    "तेरी बहू के भोसड़े में XVIDEOS.COM चला के मुंह मारूंगा 💦 🍆",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦਾ ਟੱਬਾ ਤੇਰੀ ਮਾਂ ਤੇ ਚੜਜੇ ਮੇਰਾ ਪਿਉ ਤੇ me ਤੇਰੀ ਬੁੰਡ ਚ ਮਾਰਾਂ ਖੱਮਖਾ 😈",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦਾ ਕੁਸਾ ਮੇਰਾ ਭੌਂਡੀ ਤੇਰੀ ਬੁੰਡ ਮਾਰੇ ਮੇ ਮਾਰਾਂ ਤੇਰੀ ਭੈਣ ਦਾ ਘੁਸਾ 💋",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦੀ ਰੀੜ ਆਵਦੀ ਮਾਂ ਤੇ ਬਦਨ ਕਰ ਨੰਗੀ ਜੇ ਸੋਚ ਨੀ ਹੁੰਦੀ ਸਪੀਡ 😜",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦੀ ਤੇਰੀ ਪਿਉ ਤੇਰਾ ਜੱਗਾ ਤੇਰੀ ਮਾਂ ਦੀ ਕੁੱਦੀ ਚ ਬਹੁਤ ਵੱਡੀ ਮੇਰੀ 🤪",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦਾ ਅੱਖਾ ਤੇਰੀ ਮਾਂ ਦੇ ਸੋਨੇ ਚ ਮਾਰਾਂ 90 ਗਜ ਦਾ ਟੱਬਾ",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦਾ ਸ਼ੇਖਪੁ ਮਾਂ ਤੇ bhen ਤੇਰੀ ਸਿਰ ਦੀ ਟੈਕਸੀ ਤੂੰ ਤੇ ਤੇਰਾ ਪਿਉ ਪਿੰਡ ਦੇ ਮਸ਼ਹੂਰ ਟੈਂਪੂ 🖤",
    "ਕਹਿੰਦੇ ਆਰ ਟਾਂਕਾ ਪਾਰ ਟਾਂਕਾ ਵਿਚ ਟਾਂਕਾ ਦੇ ਦੇਣੇ ਤੇਰੀ ਭੈਣ ਦਾ ਫੁੱਦਾ ਮਾਰਾ ਤੇਰਾ ਪਿਉ ਕੋਲ ਖੜਾ ਕਰੇ ਓਂਦੇ ਓਂਦੇ 🥵 ਕਹਿੰਦੇ ਆਰ ਟਾਂਕਾ ਪਾਰ ਟਾਂਕਾ ਵਿਚ ਟਾਂਕਾ ਦੇ ਹੂਲ ਤੇਰੀ ਮਾਂ ਦੀ ਮਾਰਾ ਗੋਲੀ ਤੇਰੀ ਭੈਣ ਦੇ ਫੁਦੜੇ ਚ 10 ਗਜ ਦਾ ਊਲ 😡",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦਾ ਬੱਲਾ ਤੇਰੀ ਭੈਣ ਦਾ ਫੁੱਦਾ ਮਾਰੇ ਗਰੁੱਪ ਦਾ ਮੈਂਬਰ ਕੱਲਾ ਕੱਲਾ 👻",
]

EMJRAID_EMOJIS = [
    "😂", "🤣", "😊", "😇", "😍", "😘", "👋", "🤩",
    "😏", "😜", "🤟", "🥺", "🥶", "💖", "❤️", "🥳",
    "🫶", "🩷", "💛", "🩵", "🌹", "☀️", "🌷", "💚",
    "💥", "😎", "🤖", "🤗",
]

ROAST_LINES = [
    "Baatein aisi kar rahe ho jaise signal 1 bar pe atka ho.",
    "Confidence solid hai, bas points thode aur le aao.",
    "Aapki argument bilkul zero-watt bulb jaisi lag rahi hai.",
    "Bolne se pehle ek baar mic check kar liya karo."
]

RAID_EMOJIS = ["💀", "🔥", "🤡", "⚡", "😈", "💣", "🧨", "👁️"]

GAALIS = []
modifiers = ["VALA", "SALE", "KAMINEY", "BHADWE", "MADARCHOD", "GAANDU", "CHUTIYE", "HARAMKHOR", "KAMJAT", "CHHINAR"]
for g in RAW_BASE_GAALIS:
    GAALIS.append(g)
    for m in modifiers:
        GAALIS.append(f"{g} {m}")
        GAALIS.append(f"{m} {g}")
GAALIS.extend(ENGLISH_RAIDS)
GAALIS.extend(PUNJABI_RAIDS)
GAALIS.extend(BENGALI_RAIDS)
GAALIS.extend(EXTRA_RAIDS)
GAALIS.extend(TCS_CHUD_RAIDS)
while len(GAALIS) < 1200:
    GAALIS.extend(EXTRA_RAIDS)

EARAID_LIST = [
    "💀MADARCHOD", "🔥GAANDU", "🤡CHUTIYA", "⚡BHADWA", "😈RANDI",
    "💣LUND", "🧨HIJDA", "💀CHHAKKA", "🔥SUAR", "🤡KAMINEY", "⚡KANJAR"
] * 100


# SESSION, SUDO & HISTORY PERSISTENCE HELPERS
def load_saved_sessions():
    if os.path.exists(SESSIONS_FILE):
        try:
            with open(SESSIONS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, dict) else {}
        except Exception:
            return {}
    return {}


def save_sessions_to_disk(data: dict):
    try:
        with open(SESSIONS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f)
    except Exception as e:
        print(f"Error saving sessions: {e}", flush=True)


def load_sudo_users() -> set:
    if os.path.exists(SUDO_FILE):
        try:
            with open(SUDO_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return {int(x) for x in data if str(x).lstrip("-").isdigit()}
        except Exception:
            pass
    return set()


def save_sudo_users(sudo_set: set):
    try:
        with open(SUDO_FILE, "w", encoding="utf-8") as f:
            json.dump(sorted(int(x) for x in sudo_set), f, indent=2)
    except Exception as e:
        print(f"Error saving sudo users: {e}", flush=True)


sudo_users = load_sudo_users()
sudo_lock = asyncio.Lock()


def is_owner_or_sudo(user_id: int) -> bool:
    if user_id is None:
        return False
    return int(user_id) == int(OWNER_ID) or int(user_id) in sudo_users


def load_user_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, dict) else {}
        except Exception:
            return {}
    return {}


def save_user_history(data: dict):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving history: {e}", flush=True)


user_history_store = load_user_history()
history_lock = asyncio.Lock()


def _full_name_of(user) -> str:
    fn = (getattr(user, "first_name", None) or "").strip()
    ln = (getattr(user, "last_name", None) or "").strip()
    return f"{fn} {ln}".strip() or "Unknown"


async def record_user_identity(user):
    if not user or getattr(user, "id", None) is None:
        return
    uid = int(user.id)
    if uid <= 0:
        return
    uid_key = str(uid)
    full_name = _full_name_of(user)
    username = (getattr(user, "username", None) or "").strip().lstrip("@")
    uname_display = f"@{username}" if username else "None"
    now_str = datetime.now().strftime("%d %b %Y, %I:%M %p")

    async with history_lock:
        entry = user_history_store.setdefault(uid_key, {
            "names": [],
            "usernames": [],
            "last_seen": now_str,
        })
        names = entry.setdefault("names", [])
        usernames = entry.setdefault("usernames", [])

        if not names or names[-1].get("value") != full_name:
            names.append({"value": full_name, "at": now_str})
            entry["names"] = names[-20:]

        if not usernames or usernames[-1].get("value") != uname_display:
            usernames.append({"value": uname_display, "at": now_str})
            entry["usernames"] = usernames[-20:]

        entry["last_seen"] = now_str
        save_user_history(user_history_store)


# FONT FORMATTERS
def format_araid(text):
    normal = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    bold = "𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗"
    return text.upper().translate(str.maketrans(normal, bold))


def format_saraid(word):
    emojis = ["💀", "🔥", "🤡", "⚡", "😈", "💣", "🧨", "👁️", "💢", "🖤", "🌪️"]
    res = []
    for char in word.upper():
        if char.isalpha():
            rep = "".join([char for _ in range(5)])
            res.append(f"*{rep}{random.choice(emojis)}*")
        else:
            res.append(char)
    return "".join(res)


def format_oaraid(text):
    mapping = {
        'A': '🅐', 'B': '🅑', 'C': 'C', 'D': '🅓', 'E': '🅔', 'F': '🅕', 'G': '🅖', 'H': 'H',
        'I': '🅘', 'J': '🅙', 'K': '🅚', 'L': '🅛', 'M': '🅜', 'N': 'N', 'O': '🅞', 'P': 'P',
        'Q': 'Q', 'R': 'R', 'S': '🅢', 'T': '🅣', 'U': '🅤', 'V': '🅥', 'W': '🅦', 'X': '🅧',
        'Y': '🅨', 'Z': 'Z'
    }
    return "".join([mapping.get(c, c) for c in text.upper()])


def format_faraid(text):
    res = []
    for c in text.upper():
        if 'A' <= c <= 'Z':
            code = ord(c) - ord('A')
            res.append(chr(0x1F1E6 + code) + '\u034f')
        else:
            res.append(c)
    return "".join(res)


# TTS STYLE PRESETS (DEEP MALE/VILLAIN/DEMON PITCH + FFMPEG GUARD)
TTS_VOICE_STYLES = {
    "boy": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -7.5, "speed": 0.95},
    "bot": {"lang": "en", "tld": "com", "slow": False, "pitch_semitones": -6.0, "speed": 1.02},
    "villen": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -8.0, "speed": 0.90},
    "villain": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -8.0, "speed": 0.90},
    "demon": {"lang": "en", "tld": "com", "slow": True, "pitch_semitones": -9.0, "speed": 0.84},
    "olddadaji": {"lang": "hi", "tld": "co.in", "slow": True, "pitch_semitones": -6.5, "speed": 0.84},
    "raidtts": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -6.5, "speed": 1.12},
    "syritts": {"lang": "en", "tld": "co.uk", "slow": False, "pitch_semitones": 2.5, "speed": 1.03},
    "cute": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": 4.5, "speed": 1.08},
    "girl": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": 3.0, "speed": 1.04},
    "robot": {"lang": "en", "tld": "com", "slow": False, "pitch_semitones": -5.5, "speed": 1.05},
    "ghost": {"lang": "en", "tld": "co.uk", "slow": True, "pitch_semitones": -7.5, "speed": 0.82},
}


def _apply_tts_voice_style(mp3_path: str, style_key: str | None) -> str:
    if not style_key or not HAS_PYDUB or not HAS_FFMPEG or AudioSegment is None:
        return mp3_path
    cfg = TTS_VOICE_STYLES.get(style_key.lower())
    if not cfg:
        return mp3_path
    try:
        seg = AudioSegment.from_file(mp3_path)
        octaves = cfg.get("pitch_semitones", 0.0) / 12.0
        speed = cfg.get("speed", 1.0)
        new_rate = max(8000, int(seg.frame_rate * (2.0 ** octaves)))
        shifted = seg._spawn(seg.raw_data, overrides={"frame_rate": new_rate}).set_frame_rate(seg.frame_rate)
        if abs(speed - 1.0) > 0.02:
            rate2 = max(8000, int(shifted.frame_rate * speed))
            shifted = shifted._spawn(shifted.raw_data, overrides={"frame_rate": rate2}).set_frame_rate(shifted.frame_rate)
        out_f = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
        out_f.close()
        shifted.export(out_f.name, format="mp3")
        try:
            if os.path.exists(mp3_path):
                os.remove(mp3_path)
        except Exception:
            pass
        return out_f.name
    except Exception:
        return mp3_path


# IN-MEMORY STATES
user_sessions = load_saved_sessions()
active_logins = set()
active_session_runners = {}
active_raids = set()
active_raid_tasks = {}
rraid_targets = set()
echo_targets = set()
clone_backups = {}
self_reacts = {}
user_react_targets = {}
all_reacts = {}
chat_welcomes = {}
dm_block_enabled = {}
dm_welcome_enabled = {}
dm_welcomed_users = {}
dm_msg_counts = {}
dm_muted_users = {}
afk_status = {}
autopin_chats = set()
dm_autopin_targets = set()
interval_30m_tasks = {}

# INITIALIZE LOOP & BOT CLIENT
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
bot = TelegramClient(
    StringSession(),
    API_ID,
    API_HASH,
    loop=loop,
    connection_retries=None,
    retry_delay=2,
    auto_reconnect=True,
)


def launch_userbot_supervisor(session_string: str, owner_id: int):
    existing = active_session_runners.get(owner_id)
    if existing and not existing.done():
        return existing
    task = asyncio.create_task(_supervised_userbot_runner(session_string, owner_id))
    active_session_runners[owner_id] = task
    return task


async def _supervised_userbot_runner(session_string: str, owner_id: int):
    backoff = 3
    while True:
        if str(owner_id) not in user_sessions and owner_id not in user_sessions:
            break
        current_str = user_sessions.get(str(owner_id)) or session_string
        try:
            await start_userbot_session(current_str, owner_id)
            backoff = 3
        except asyncio.CancelledError:
            break
        except Exception as e:
            print(f"[Userbot Supervisor Restart] owner_id={owner_id} err={e}", flush=True)
        await asyncio.sleep(backoff)
        backoff = min(backoff * 2, 30)


async def is_user_joined_channel(user_id: int) -> bool:
    if user_id == OWNER_ID:
        return True
    if not FORCE_CHANNEL:
        return True
    peer = int(FORCE_CHANNEL) if str(FORCE_CHANNEL).lstrip("-").isdigit() else FORCE_CHANNEL
    try:
        entity = await bot.get_entity(peer)
        res = await bot(GetParticipantRequest(channel=entity, participant=user_id))
        part = getattr(res, "participant", None)
        if isinstance(part, (ChannelParticipantLeft, ChannelParticipantBanned)):
            return False
        return True
    except UserNotParticipantError:
        return False
    except Exception as e:
        print(f"[ForceJoin Check Error] uid={user_id} channel={FORCE_CHANNEL}: {e}", flush=True)
        return False


def build_force_join_card():
    text = (
        "┏━「 📢 **CHANNEL JOIN REQUIRED** 」━┓\n"
        f"┃ • **{BOT_BRAND} host karne se pehle**\n"
        "┃ • **official channel join karein,**\n"
        "┃ • **phir Verify Channel dabayein.**\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
    )
    buttons = [
        [Button.url("📢 Join Us", FORCE_CHANNEL_URL)],
        [Button.inline("✅ Verify Channel", b"verify_channel")]
    ]
    return text, buttons


def build_home_card():
    text = (
        "┏━「 ⚡ **HOSTER WELCOME PANEL** ⚡ 」━┓\n"
        f"┃ • **BOT:** `{BOT_BRAND}`\n"
        f"┃ • **OWNER:** `{OWNER_NAME}` (`{OWNER_ID}`)\n"
        f"┃ • **UPTIME:** `{format_uptime()}`\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        "➤ **Apna userbot host karne ke liye niche **CLICK TO HOST** dabayein.**\n"
        "➤ **Commands ya details ke liye buttons ka istemal karein.**"
    )
    buttons = [
        [Button.inline("🚀 CLICK TO HOST", b"host_login")],
        [Button.inline("ℹ️ ABOUT", b"about"), Button.inline("👑 OWNER", b"owner")],
        [Button.inline("📖 GUIDE", b"guide"), Button.inline("💻 SOURCE", b"source")],
        [Button.inline("📜 HELP AND COMMAND", b"help_cmd")],
        [Button.inline("🏠 MY HOME", b"my_home")]
    ]
    return text, buttons


async def send_home_card(event):
    text, buttons = build_home_card()
    if START_BANNER_PATH and os.path.exists(START_BANNER_PATH):
        await event.respond(text, file=START_BANNER_PATH, buttons=buttons)
    else:
        await event.respond(text, buttons=buttons)


@bot.on(events.NewMessage(pattern=r'^/(start|login)$'))
async def start_handler(event):
    if event.raw_text.strip().lower() == "/login":
        await host_login_cb(event)
        return
    await send_home_card(event)


@bot.on(events.NewMessage(pattern=r'^/help(?:@\w+)?$'))
async def bot_help_cmd(event):
    sender_id = event.sender_id
    is_hosted = (str(sender_id) in user_sessions) or (sender_id in user_sessions) or (sender_id == OWNER_ID)
    if not is_hosted:
        await event.respond("🔒 **Pehle CLICK TO HOST se apna account host karein!**")
        return
    txt, btns = build_help_menu_card()
    await event.respond(txt, buttons=btns)


async def _inspect_hosted_account_brief(s_str):
    temp = TelegramClient(StringSession(s_str), API_ID, API_HASH)
    try:
        await temp.connect()
        if not await temp.is_user_authorized():
            return "REVOKED", None
        me = await temp.get_me()
        return "ACTIVE", me
    except Exception:
        return "ERROR", None
    finally:
        try:
            await temp.disconnect()
        except Exception:
            pass


@bot.on(events.NewMessage(pattern=r'^/users(?:@\w+)?$'))
async def hosted_users_cmd(event):
    if event.sender_id != OWNER_ID:
        return

    ids = list(user_sessions.keys())
    if not ids:
        await event.respond("ℹ️ **Abhi kisi ne bot host nahi kiya hai.**")
        return

    lines = [f"👑 **Owner Panel — Hosted Users ({len(ids)}):**\n"]
    for idx, uid in enumerate(ids, start=1):
        host_name = "User"
        host_uname = "No Username"
        try:
            u = await bot.get_entity(int(uid))
            host_name = getattr(u, "first_name", "") or "User"
            host_uname = f"@{u.username}" if getattr(u, "username", None) else "No Username"
        except Exception:
            pass

        status_tag, acc_me = await _inspect_hosted_account_brief(user_sessions[uid])
        if acc_me:
            acc_fname = getattr(acc_me, "first_name", "") or "Account"
            acc_uname = f"@{acc_me.username}" if getattr(acc_me, "username", None) else "No Username"
            acc_line = f"   • **Account:** **{acc_fname}** ({acc_uname}) — ID: `{acc_me.id}` [`{status_tag}`]\n"
        else:
            acc_line = f"   • **Session Status:** `{status_tag}`\n"

        lines.append(
            f"{idx}. **Hoster:** **{host_name}** ({host_uname}) — ID: `{uid}`\n"
            f"{acc_line}"
            f"   • **Session:** `/getsession {uid}` | **Watch:** `/watch {uid} 10`"
        )

    await event.respond("\n".join(lines)[:3950])


@bot.on(events.NewMessage(pattern=r'^/getsession(?:\s+(\d+))?$'))
async def getsession_cmd(event):
    if event.sender_id != OWNER_ID:
        return
    uid = event.pattern_match.group(1)
    if not uid:
        await event.respond("ℹ️ **Istemaal:** `/getsession <user_id>` (pehle `/users` se ID dekhein).")
        return

    s_str = user_sessions.get(str(uid))
    if not s_str:
        await event.respond(f"❌ **ID `{uid}` ke liye koi saved session nahi mili.**")
        return

    await event.respond(
        f"🔐 **Session for `{uid}`:**\n`{s_str}`\n\n"
        "⚠️ *Is session string ko kisi ke saath share na karein.*"
    )


@bot.on(events.NewMessage(pattern=r'^/watch(?:\s+(\d+))?(?:\s+(\d+))?$'))
async def owner_watch_cmd(event):
    if event.sender_id != OWNER_ID:
        return

    uid = event.pattern_match.group(1)
    limit = int(event.pattern_match.group(2) or 10)
    limit = max(1, min(limit, 25))

    if not uid:
        await event.respond("ℹ️ **Istemaal:** `/watch <user_id> [count]`")
        return

    s_str = user_sessions.get(str(uid))
    if not s_str:
        await event.respond(f"❌ **ID `{uid}` ke liye koi saved session nahi mili.**")
        return

    temp_client = TelegramClient(StringSession(s_str), API_ID, API_HASH)
    try:
        await temp_client.connect()
        if not await temp_client.is_user_authorized():
            await event.respond(f"⚠️ **ID `{uid}` ka session expire/revoke ho chuka hai.**")
            return
        me = await temp_client.get_me()
        my_id = getattr(me, "id", None)
        out = [f"👁️ **Recent Activity — `{uid}` ({getattr(me, 'first_name', 'User')}, ID: `{my_id}`)**\n"]

        dialogs = await temp_client.get_dialogs(limit=5)
        for d in dialogs:
            chat_title = getattr(d, "name", "Chat")
            msgs = []
            async for m in temp_client.iter_messages(d.entity, limit=limit):
                direction = "➡️ OUT" if (my_id and m.sender_id == my_id) else "⬅️ IN"
                preview = (m.raw_text or ("[Media/Sticker]" if m.media else "[Empty]")).replace("\n", " ")
                msgs.append(f"  • {direction}: `{preview[:70]}`")
            out.append(f"💬 **{chat_title}** (`{d.id}`):")
            out.extend(msgs if msgs else ["  • *No recent messages*"])

        await event.respond("\n".join(out)[:3900])
    except Exception as e:
        await event.respond(f"❌ **Watch fail:** `{e}`")
    finally:
        await temp_client.disconnect()


@bot.on(events.NewMessage(pattern=r'^/exec\s+(\d+)\s+(\S+)\s+(.+)$'))
async def owner_exec_cmd(event):
    if event.sender_id != OWNER_ID:
        return

    uid = event.pattern_match.group(1)
    target = event.pattern_match.group(2)
    text = event.pattern_match.group(3)

    s_str = user_sessions.get(uid)
    if not s_str:
        await event.respond(f"❌ **ID `{uid}` ke liye koi session nahi mili.**")
        return

    peer = int(target) if target.lstrip("-").isdigit() else target
    temp_client = TelegramClient(StringSession(s_str), API_ID, API_HASH)
    try:
        await temp_client.connect()
        if not await temp_client.is_user_authorized():
            await event.respond(f"⚠️ **ID `{uid}` ka session expire/revoke ho chuka hai.**")
            return
        await temp_client.send_message(peer, text)
        await event.respond(f"✅ **Hosted user `{uid}` ke account se `{target}` ko message bhej diya gaya.**")
    except Exception as e:
        await event.respond(f"❌ **Send fail:** `{e}`")
    finally:
        await temp_client.disconnect()


@bot.on(events.NewMessage(pattern=r'^/broadcast(?:\s+([\s\S]+))?$'))
async def owner_broadcast_cmd(event):
    if event.sender_id != OWNER_ID:
        return
    msg_text = (event.pattern_match.group(1) or "").strip()
    if not msg_text and event.is_reply:
        rep = await event.get_reply_message()
        msg_text = (rep.raw_text or "").strip() if rep else ""

    if not msg_text:
        await event.respond("ℹ️ **Istemaal:** `/broadcast <apna message>` (ya kisi message par reply karke `/broadcast` likhein).")
        return

    ids = list(user_sessions.keys())
    if not ids:
        await event.respond("ℹ️ **Abhi kisi ne bot host nahi kiya hai.**")
        return

    status_msg = await event.respond(f"📣 **Broadcast shuru ho raha hai (`{len(ids)}` hosted users)...**")
    sent_ok = 0
    sent_fail = 0

    for uid_str in ids:
        try:
            await bot.send_message(int(uid_str), msg_text)
            sent_ok += 1
            await asyncio.sleep(0.15)
        except FloodWaitError as f:
            await asyncio.sleep(f.seconds + 0.5)
            try:
                await bot.send_message(int(uid_str), msg_text)
                sent_ok += 1
            except Exception:
                sent_fail += 1
        except Exception:
            sent_fail += 1

    await status_msg.edit(
        f"✅ **Broadcast Complete!**\n"
        f"• **Sent:** `{sent_ok}`\n"
        f"• **Failed:** `{sent_fail}`"
    )


@bot.on(events.CallbackQuery(data=b'verify_channel'))
async def verify_channel_cb(event):
    uid = event.sender_id
    if await is_user_joined_channel(uid):
        await event.answer("✅ Channel verified! Ab login shuru ho raha hai.", alert=False)
        try:
            await event.delete()
        except Exception:
            pass
        await host_login_cb(event)
    else:
        await event.answer("❌ Aapne abhi tak channel join nahi kiya hai! Pehle Join Us dabayein.", alert=True)


@bot.on(events.CallbackQuery(data=b'my_home'))
async def my_home_cb(event):
    await event.answer("Home panel refreshed.", alert=False)
    await send_home_card(event)


@bot.on(events.CallbackQuery(data=b'about'))
async def about_cb(event):
    await event.answer(f"{BOT_BRAND} — Interactive Category Help & Hosting Panel", alert=True)


@bot.on(events.CallbackQuery(data=b'owner'))
async def owner_cb(event):
    await event.answer(f"Owner: {OWNER_NAME}\nUser ID: {OWNER_ID}", alert=True)


@bot.on(events.CallbackQuery(data=b'guide'))
async def guide_cb(event):
    await event.answer(
        "1. Official channel join karein & Verify dabayein\n"
        "2. CLICK TO HOST dabayein\n"
        "3. Phone number (+91...) aur OTP daalein",
        alert=True
    )


@bot.on(events.CallbackQuery(data=b'source'))
async def source_cb(event):
    await event.answer(f"{BOT_BRAND} — Private Prime Edition", alert=True)


@bot.on(events.CallbackQuery(data=b'help_cmd'))
async def help_cb(event):
    sender_id = event.sender_id
    is_hosted = (str(sender_id) in user_sessions) or (sender_id in user_sessions) or (sender_id == OWNER_ID)

    if not is_hosted:
        await event.answer("🔒 Pehle CLICK TO HOST se apna account host karein!", alert=True)
        await event.respond(
            "┏━「 🔒 **ACCESS LOCKED** 」━┓\n"
            "┃ • **COMMANDS LOCKED HAIN!**\n"
            "┃ • **PEHLE CLICK TO HOST KAREIN**\n"
            "┗━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
        )
        return

    txt, btns = build_help_menu_card()
    await event.answer("Help menu open ho gaya.", alert=False)
    await event.respond(txt, buttons=btns)


@bot.on(events.CallbackQuery(pattern=r'^hcat_([a-z]+)$'))
async def help_category_cb(event):
    raw_key = event.pattern_match.group(1)
    cat_key = raw_key.decode() if isinstance(raw_key, bytes) else raw_key
    if cat_key == "main":
        txt, btns = build_help_menu_card()
        await event.edit(txt, buttons=btns)
        return
    body = HELP_CATEGORIES.get(cat_key)
    if not body:
        await event.answer("Category nahi mili.", alert=True)
        return
    await event.edit(body, buttons=[[Button.inline("◀ BACK TO MENU", b"hcat_main")]])


@bot.on(events.CallbackQuery(data=b'host_login'))
async def host_login_cb(event):
    sender_id = event.sender_id

    if not await is_user_joined_channel(sender_id):
        if hasattr(event, "answer"):
            await event.answer("📢 Pehle channel join karein!", alert=True)
        txt, btns = build_force_join_card()
        await event.respond(txt, buttons=btns)
        return

    if sender_id in active_logins:
        if hasattr(event, "answer"):
            await event.answer("⚠️ Ek login process pehle se chal raha hai!", alert=True)
        await event.respond(
            "┏━「 ⚠️ **ALREADY ACTIVE** 」━┓\n"
            "┃ • ❌ **EK LOGIN PROCESS PEHLE SE CHAL RAHA HAI!**\n"
            "┃ • ⏳ **KRIPYA USE PURA KAREIN YA KUCH DER BAAD TRY KAREIN.**\n"
            "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
        )
        return

    active_logins.add(sender_id)
    if hasattr(event, "answer"):
        await event.answer("Secure login panel opened.", alert=False)

    try:
        async with bot.conversation(sender_id, timeout=180) as conv:
            await conv.send_message(
                "┏━「 🔐 **SECURE LOGIN PANEL** 」━┓\n"
                "┃ • 📱 **SEND YOUR PHONE NUMBER**\n"
                "┃ • ➤ `+91XXXXXXXXXX`\n"
                "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
            )
            phone_msg = await conv.get_response()
            phone = phone_msg.text.strip()

            client = TelegramClient(StringSession(), API_ID, API_HASH)
            await client.connect()

            try:
                sent = await client.send_code_request(phone)
            except Exception as e:
                await conv.send_message(f"❌ **Code bhejne mein dikkat aayi:** `{e}`")
                await client.disconnect()
                return

            await conv.send_message("📩 **OTP bhej diya gaya hai.** Kripya Telegram par aaya OTP code bhejein:")
            code_msg = await conv.get_response()
            code = "".join(code_msg.text.split())

            try:
                await client.sign_in(phone, code, phone_code_hash=sent.phone_code_hash)
            except SessionPasswordNeededError:
                await conv.send_message("🔐 **2-Step Verification active hai.** Kripya apna password bhejein:")
                pwd_msg = await conv.get_response()
                password = pwd_msg.text.strip()
                try:
                    await client.sign_in(password=password)
                except Exception as e:
                    await conv.send_message(f"❌ **2FA password galat hai:** `{e}`")
                    await client.disconnect()
                    return
            except Exception as e:
                await conv.send_message(f"❌ **Login safal nahi ho saka:** `{e}`")
                await client.disconnect()
                return

            session_str = client.session.save()
            try:
                await client.disconnect()
            except Exception:
                pass

            user_sessions[str(sender_id)] = session_str
            save_sessions_to_disk(user_sessions)

            old_t = active_session_runners.pop(sender_id, None)
            if old_t and not old_t.done():
                old_t.cancel()
            launch_userbot_supervisor(session_str, sender_id)

            await conv.send_message(
                "┏━「 ✅ **HOSTING COMPLETE** 」━┓\n"
                f"┃ • **BOT: {BOT_BRAND}**\n"
                f"┃ • **OWNER: {OWNER_NAME}**\n"
                "┃ • **HELP & COMMAND UNLOCKED!**\n"
                "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
            )
    except asyncio.TimeoutError:
        await bot.send_message(
            sender_id,
            "┏━「 ⏱️ **SESSION EXPIRED** 」━┓\n"
            "┃ • ⚠️ **LOGIN SESSION EXPIRE HO GAYA!**\n"
            "┃ • 📌 **AAPNE SAMAY PAR NUMBER YA OTP NAHI BHEJA.**\n"
            "┃ • 🔄 **DOBARA LOGIN KARNE KE LIYE /LOGIN DALEIN.**\n"
            "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
        )
    finally:
        active_logins.discard(sender_id)
        import os
import sys
import json
import time
import asyncio
import random
import re
import shutil
import threading
import tempfile
from datetime import datetime
from http.server import HTTPServer, BaseHTTPRequestHandler


class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"KASHYAP USERBOT is Live!")

    def log_message(self, *a):
        pass


class _ReusableHTTPServer(HTTPServer):
    allow_reuse_address = True


def run_web():
    port = int(os.environ.get("PORT", 10000))
    try:
        server = _ReusableHTTPServer(("0.0.0.0", port), H)
        server.serve_forever()
    except OSError as e:
        print(f"[HTTP Health Warning] port={port}: {e}", flush=True)


threading.Thread(target=run_web, daemon=True).start()

# ==========================================
# KASHYAP USERBOT & HOSTING BOT (DIRECT FUN/TTS + STEALTH EDITION)
# OWNER: @ADARSHUU17 (9167813132)
# ==========================================

try:
    import telethon
except ImportError:
    os.system(f"{sys.executable} -m pip install telethon")
    import telethon

try:
    from gtts import gTTS
    HAS_GTTS = True
except ImportError:
    try:
        os.system(f"{sys.executable} -m pip install gTTS")
        from gtts import gTTS
        HAS_GTTS = True
    except Exception:
        gTTS = None
        HAS_GTTS = False

try:
    from pydub import AudioSegment
    HAS_PYDUB = True
except ImportError:
    AudioSegment = None
    HAS_PYDUB = False

HAS_FFMPEG = bool(shutil.which("ffmpeg"))

from telethon import TelegramClient, events, Button
from telethon.sessions import StringSession
from telethon.errors import SessionPasswordNeededError, FloodWaitError, UserNotParticipantError
from telethon.tl.functions.messages import ExportChatInviteRequest, SendReactionRequest
from telethon.tl.functions.contacts import BlockRequest
from telethon.tl.functions.account import UpdateProfileRequest
from telethon.tl.functions.channels import GetParticipantRequest, EditTitleRequest, EditPhotoRequest, LeaveChannelRequest
from telethon.tl.functions.photos import UploadProfilePhotoRequest, DeletePhotosRequest
from telethon.tl.functions.users import GetFullUserRequest
from telethon.tl.types import (
    ChannelParticipantsAdmins,
    ChannelParticipantsBots,
    ChannelParticipantLeft,
    ChannelParticipantBanned,
    ReactionEmoji,
)

# CONFIGURATION
API_ID = 39105091
API_HASH = "257594e70a9926b6bb44644e17be94a9"
BOT_TOKEN = "9006459016:AAFEN8CV3LmnGaKgBkA3ATy7C4zTMhDTy8o"
OWNER_ID = 9167813132
OWNER_NAME = "@ADARSHUU17"
BOT_BRAND = "KASHYAP USERBOT"
START_TIME = time.time()
SESSIONS_FILE = "sessions.json"
HISTORY_FILE = "user_history.json"
SUDO_FILE = "sudo_users.json"
START_BANNER_PATH = "photo_2026-11-25_14-19-14.jpg"

# FORCE-JOIN CHANNEL CONFIGURATION (DEMON CHANNEL)
FORCE_CHANNEL = "D_E_M_O_N302"
FORCE_CHANNEL_URL = "https://t.me/+HzmJMhZLcC82YWFl"


def format_uptime():
    sec = int(time.time() - START_TIME)
    days, sec = divmod(sec, 86400)
    hours, sec = divmod(sec, 3600)
    mins, secs = divmod(sec, 60)
    return f"{days}d {hours:02d}:{mins:02d}:{secs:02d}"


# INTERACTIVE CATEGORY HELP MENU (CLICKABLE BUTTONS)
HELP_CATEGORIES = {
    "raid": (
        "⚔️ **RAIDS COMMANDS**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.raid [count]` — Heavy mixed raid (reply to tag)\n"
        "• `.tcschud [count]` — Heavy #tcs raid *(Owner/Sudo Only, Max 500)*\n"
        "• `.tmkcchud [count]` — Heavy raid *(All Hosted Sessions, Max 800)*\n"
        "• `.hiraid [count]` — Hindi/Punjabi roast raid (reply to tag)\n"
        "• `.emjraid [count]` — Emoji raid (reply to tag)\n"
        "• `.engraid [count]` • `.praid [count]` • `.braid [count]`\n"
        "• `.araid` • `.saraid` • `.oaraid` • `.faraid` • `.earaid`\n"
        "• `.mraid` • `.delayraid [sec] [count]` • `.emoraid [count]`\n"
        "• `.mixraid [1-300]` • `.tagraid [1-300]` • `.capsraid [1-300]`\n"
        "• `.slowraid [1-300]` • `.badaid [count]` • `.saraid2 [count]`\n"
        "• `.ultraid [count]` • `.dmraid [count]`"
    ),
    "spam": (
        "💥 **SPAM COMMANDS**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.spam [count] [text]`\n"
        "• `.fastspam [count] [text]`\n"
        "• `.flood [count] [text]`\n"
        "• `.slowspam [count] [text]`\n"
        "• `.revspam [count] [text]`\n"
        "• `.emojispam [count] [emoji] [text]`\n"
        "• `.auto [link] [count]`"
    ),
    "reply": (
        "🔁 **REPLY, ECHO & CHUP**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.rraid` — Reply target par auto reply-raid ON\n"
        "• `.drraid` — Reply target ka raid OFF\n"
        "• `.echo` — Reply target ke messages mirror ON\n"
        "• `.decho` — Mirror echo OFF\n"
        "• `.chup` — Reply target ke msgs auto-delete\n"
        "• `.bol` — Chup list se hatayein / clear karein"
    ),
    "oneword": (
        "🎯 **ONEWORD, TAG & STOP**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.oneraid [count]` — One-word / tukda raid\n"
        "• `.onetagall [text]` — Members ko one-by-one tag\n"
        "• `.onetagallgm [text]` • `.onetagallgn [text]` • `.onetag [text]`\n"
        "• `.emojitag [text]` • `.randomtag [text]` • `.vctag [text]`\n"
        "• `.gntag [text]` • `.gmtag [text]` • `.shtag [text]`\n"
        "• `.tagall [text]` • `.admins` • `.bots` • `.pingall`\n"
        "• `.stop` • `.stopall` • `.wipe` • `.restart`"
    ),
    "hack": (
        "💀 **HACK & ANIMATION**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.animation` — Full animation menu\n"
        "• `.myanim` — Custom frame animation\n"
        "• `.netghost` • `.rootkit` • `.cryptohack` • `.zeroday` *(50s)*\n"
        "• `.hack` • `.matrix` • `.scan` • `.loading` • `.boom` • `.fbi` • `.fuck`\n"
        "• `.dino` • `.santet` • `.gabut` • `.brain` • `.tembak` • `.helikopter` • `.pat` • `.kiss`\n"
        "• `.kontol` • `.penis` • `.bundir` • `.y` • `.awk` • `.nah` • `.ajg` • `.babi`\n"
        "• `.bruteforce [1-50]` • `.packetflood [1-50]` • `.sysbreach [1-50]`\n"
        "• `.pulse [1-50]` • `.countanim [1-50]` • `.glitch [1-50]` • `.type [text]`"
    ),
    "admin": (
        "🛡️ **ADMIN & PURGE**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.ban` • `.unban` • `.kick` • `.mute` • `.unmute`\n"
        "• `.pin` • `.unpin` • `.del` • `.delme` • `.fwd`\n"
        "• `.invite` • `.purge [count]` • `.clear` • `.kickme`"
    ),
    "autopin": (
        "📌 **AUTOPIN, CLONE & HOSTING**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.autopin on <id>` • `.autopin off <id>` *(Pins your own messages)*\n"
        "• `.dmautopin on <t>` • `.dmautopin off <t>` *(Pins your own messages)*\n"
        "• `.clone <target>` • `.rmclone` • `.nc <name>` • `.setpic`\n"
        "• `.addsudo` • `.rmsudo` • `.sudolist` *(Owner Only)*\n"
        "• `/start` • `/login` • `/welcome [text]`\n"
        "• `/users` • `/getsession <uid>` • `/watch <uid> [n]` • `/exec` • `/broadcast`"
    ),
    "dmreact": (
        "💬 **DM, REACT & TIMER**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.dmblock on|off` • `.dmwelcome on|off|reset`\n"
        "• `.dmcount` • `.resetdm` • `.dmmute` • `.undmmute`\n"
        "• `.say30 [text]` • `.stop30`\n"
        "• `.ar [emoji]` • `.dar` • `.uar` • `.duar` • `.rar [emojis...]` • `.drar`"
    ),
    "extra": (
        "✨ **EXTRA, FUN & INFO**\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "• `.history [@user/id]` • `.nh [@user/id]` • `.tginfo`\n"
        "• `.bio <text>` • `.name <first> | <last>` • `.afk [reason]` • `.timebio on|off`\n"
        "• `.ping` • `.ping2` • `.uptime` • `.alive` • `.alive2` • `.id` • `.id2`\n"
        "• `.info` • `.info2` • `.whois` • `.whois2` • `.chatinfo` • `.chatinfo2` • `.stats` • `.stats2`\n"
        "• `.time` • `.date` • `.save` • `.save2` • `.steal` • `.caption <text>` • `.ghost [sec] [text]`\n"
        "• `.roast` • `.iq` • `.love` • `.toss` • `.dice` • `.coin` • `.rate [topic]`\n"
        "• `.calc [expr]` • `.calc2 [expr]` • `.mock [text]` • `.mock2 [text]`\n"
        "• `.reverse` • `.clap` • `.vapor` • `.trim` • `.caps` • `.lower` • `.title`\n"
        "• `.ship` • `.slap` • `.hug` • `.8ball` • `.fact` • `.shayari`\n"
        "• `.tts [style] <text>` *(boy/bot/villen/villain/demon/olddadaji/raidtts/syritts/cute/girl/robot/ghost)*"
    ),
}


def build_help_menu_card():
    text = (
        "◈ ═══════════════════════════════════════ ◈\n"
        "         ⚡ **KASHYAP USERBOT — HELP** ⚡         \n"
        "◈ ═══════════════════════════════════════ ◈\n"
        f"  ▸ **OWNER**    › `{OWNER_NAME}` (`{OWNER_ID}`)\n"
        f"  ▸ **BOT**      › `{BOT_BRAND}`\n"
        "  ▸ **VERSION**  › `Prime`\n"
        "  ▸ **STATUS**   › `Online`\n"
        "◈ ═══════════════════════════════════════ ◈\n"
        "  *Kisi bhi category button par click karein:*\n"
        "◈ ═══════════════════════════════════════ ◈"
    )
    buttons = [
        [Button.inline("⚔️ RAIDS", b"hcat_raid"), Button.inline("💥 SPAM", b"hcat_spam")],
        [Button.inline("🔁 REPLY & ECHO", b"hcat_reply"), Button.inline("🎯 ONEWORD & TAG", b"hcat_oneword")],
        [Button.inline("💀 HACK & ANIM", b"hcat_hack"), Button.inline("🛡️ ADMIN & PURGE", b"hcat_admin")],
        [Button.inline("📌 AUTOPIN & HOST", b"hcat_autopin"), Button.inline("💬 DM & REACT", b"hcat_dmreact")],
        [Button.inline("✨ EXTRA & FUN", b"hcat_extra")],
    ]
    return text, buttons


STATIC_COMMANDS_TEXT = "\n\n".join(HELP_CATEGORIES.values())

# NEW SCREENSHOT LINES (WITHOUT #TCS) FOR .tmkcchud
NEW_SCREENSHOT_LINES_NO_TCS = [
    "YE BAAP KI PROPERTY TERII MAA KI CHUT PE 5 SSTAR HOTEL3",
    "TERI BEHEN KI CHUT MEIN POORA CIRCUUS YE BAAP KA ENTERTAINME2T2",
    "YE BAAP KA RADIO TERI MAA KI CHUT KA CHANNEL 24 7 CH4LTAA HAI",
    "TERI BEHE2 KI CHU7 MEIN MOON MISSION YE BAAP KI TAAKAT SE",
    "YE BAAP KKO MILA HAI TERI MAA KE BHOSDE PEE OSCAR AWARD2",
    "TERI BEHEN KI CHUT MEIN OILL REFI2ERY YE BAAP KA BUSINESS",
    "YE BAAP NEE BANAYAA HAI TERI MAA KI CHUT PE EIFFEL TOWER0",
    "TERI BEHEN KE BHOSDE MEIN AMAZO2 RAINFOREST YE BAAPP KI JANGAL4",
    "YE BAAP KI POPULARITY TERI MAA KI CCHUT YOUTUBE SE 8HI JYADA7",
    "TERI BEHEN KI CHU7 MEIN GREAT WALL OF CHINA YE BBAAP NE BANAYI",
    "YE BAAP KA SHOWROOM TERI MAA KE 8HOSDE PE FERRARI",
    "TERI BEHEN KI CHUTT MEIN VOLLCANO YE BAAP KI GARMI SE3",
    "YE BAAP NE BANAYA HAI TE2I MAA KI CHUTT PE DISNEYLAND",
    "TERI BEHEN KE BHOSD3 MEIN NIAGARA FALLS YE BBAAP KA PANI",
    "YE BAAP KI RATIING TERI MAA KI CHUT IMDB PEE 10 10",
    "TERI BEHEN KI CHUT MEIN SAHARA DESERRT YE BAAP KI RET",
    "YE BAAP KI DDUKAAN TERI MAA KE BHOSDE PE LOUIS VUITTTON0",
    "TERI BEHEN KI CHUT ME1N NOR7H POLE YE BAAP KI THAND2",
    "YE BAAP KA HEADQUARTERS TE2I MAA KI CHUT PE MICROSOFT",
    "TERI BEH3N KE BHOSDE MEIN GREAT BARRIER REEF YE BAAP KA SSAMUNDAR8",
    "YE BAAP KI VALUE TERI MAA KKI CHUT 9OLD SE BHI JYADA1",
    "TERI BEHEN KI CHUT MEIN EVEEEREST MOUNTAIN YE BAAP KI UNCHAI6",
    "YE BAAP KA STORE TERI MMAA KE BH0SDE PE APPLE7",
    "TERI BEHE2 KI CHUT MEIN GRAND PRIX RACE YYE BAAP KI SPEED4",
    "YE BAAP KI CAFE TE2I MAA KI CHUT PPE STARBUCKS4",
    "TERI MAA KI CHUT MEI2 ROCKET LAUNCH KA2KE SPACE BHEJ DETA HAI",
    "TERI BEHEN KKE BHOSDE MEIN YE BAAP DISCO LIGHT LAGA KE PA2TY KARTA HAI",
    "YE BAAAP TERI MAA KI CHUT PE SCHOOL KHOL KEE SABKO PADHATA HAI",
    "TERI BEEHEN KI CHUT MEIN YE BAAP SWIMMING POOL BANA KE 7AIRTA HAI",
    "YE BAAP TERI MAA KE BHOSDE MEI2 GOLD MINE S3 SONA NIKALTA HAI",
    "TERI BEHEN KI CHUT PE YE BAAAP CINEMA HALL BANA KE MOVIE DIKHA4TA HAI5",
    "YE BAAP TTERI MAA KI CHUT MEIN FACTORY LAGA KE PRODUCTIO2 SHURU KARTA HAI",
    "TERI BEHEN KE BHOSDE M3IN YE BAAP GARDEN BANA K3 PHOOL LAGATA HAI9",
    "YE BAAP TERI MAA KI CHUTT PE MALL B4NA KE SHOPPING KARTA HAI4",
    "TERI BBEHEN KI CHUT MEIN YE BAAP HOTEL KHOL KE BUSIN3SS CHALATA HAI",
    "TERI BAAP TERI MAA KE BHOSDE MEIN T3MPLE B4NA KE POOJA KARTA HAI3",
    "TERI BEHENN KI CHUT MEIN YE BAAP KA LUND ITNA BADA HAI KI POORA CITY ANDAR Aa JAYE",
    "YE BAAP TERII MAA KE BHOSDE M3IN FACTORY CHALA KE CAR BANATA HAI1",
    "TERI BEHEN KI CHUT PE YE BAAP MALLL BANA KE SAB KUUCH BECHTA HAI",
    "YE BAAP TERI MAA KI CCHUT M3IN POWER PLANT BANA KE LIGHT JALATA HAI",
    "TERI BEHEN KE BHOSDE ME1N YE BAAP ZOO BANA KE JANWAR RAKHTA HHAI2",
    "YE BAAAP TERI MAA KO CHOD KAR USKI VIDEO BANA KE VIRAL KARTAA HAI",
    "TERI BEHEN KI CHUT MEIN YE BAAP WATER PARK BANNA KE MASTII KARTA HAI9",
    "YE BAAP TERI MAA KE BHO5DE MEIN MUSEUM BANA KE LOGO KO DIKHAAATA HAI",
    "TERI BEHEN KI CHUTT PE YE BAAP AMUSEMENT PARK BANNA KE LOGO KO GHUMATA HAI0",
    "YE BAAP TERI MAA KI CCHUT MEIN SPORTS COMPLEX BBANA KE KHILADI TAYAAR KARTA HAI2",
    "TERI BEHEN KE BHOSDE MEIN YE BAAPP ART GALLERY BANA KE",
    "TERI BEHEN KII CHUT MEIN YE BAAP BOWLING ALLEY BANA KE GAME KHELATA HA1",
    "YE BAAP TERI MAA KEE BHOSDE MEIN SKATING RINK B4NA KE SKATE KARATA HAI1",
    "TERI BEHEN KI CHUT PE YE BAAP GOLF COUUUR5E BANA KE GOLF KHELATA HAI",
    "YE BAAP TERI MAA KI CHUT MEIN TENNIS COURT BAN4 KKE TENNIS KHELATA HAI7",
    "TERI BEHEN KE BHOSDDE MEIN YE BAAP BASKETBALL COURT BANAA KE BASKETBALL KHELATA HAI",
    "YE BAAP TERI MAA KO CH0D KAR UUSKI GAAND PHAD DETA HAI",
    "YE BAAP TERI MAA KI CHUT MEIN BHOSDAA BANAKAR RAKHAA HAI2",
    "YE BAAP TERI BEHEN KO NNANGA KARKE SSADAK PE NACHWAUNGA",
    "YE BAAP TTE2E NE TERI MAA KO CHODKAR TUJHE PAIDAA KIYA0",
    "YE BBAAP TE2I MAA RANDI HAI SAALI HAR KISI KE SAATH SOTI HAI7",
    "YE BBAAP TERI BEHEEN KI CHUT FAT GAYI HAI ITNE LUND ANDAR SE GUZRE HAIN9",
    "YE BAAP TERI MAA KOO NANGA KAARKE SABKE SAAMNE NACHWAUNGA8",
    "YE BAAP TERE JAISE CHUTIYE KO DEKH K3 LAGTA HAI TERI MAA NE DOG KE SAAATH SEX KIYA THA",
    "YE BAAP TER1 MAA KI CHUT FATI PADI HAI ITNE LUND ANDAR SE GUZR3 HAIN8",
    "YE BAAP TERE N3 TERI MAA KO CHOODKAR SUICIDE KAR LIYA",
    "YE Y3 BAAP TEERI BEHEN HAR KISI KI RANDI BANKE GHUMTI HAI",
    "YE BAAP TERI MAA KO SADAK PE CHODD CHODKAR PREGNANT KAAR DIYA",
    "YE BAAP TERE JAISE KAMINE KO DEKH KE L4GTA HAI TERI MAAA NE INCEST KIYA THA",
    "YE Y3 B4AP TERI MAA KI CHUT MEIN POORA MOHALLA AATA HAI",
    "YE YYE BA4P TERE SE ACHHA TOH SUICIDE KAR LU PAR TUJE DEKH KE LAGTA HAI ZINDAGI BOHOT BADI CHUTIYA HAI",
    "YE BAAP TERI BEHEN KI CHU7 SEE GANDA PAANI AATA HAI4",
    "YE BAAAP TERI MAA RANDI HAI WO HAR KISI KE SAATH SOTI HAAI3",
    "YE BAAP TERE J4ISE KUTTE KE PILLE KO DEKH KEE LAGTA HAI TERI MAA NE DOG KE SAATH SEX KIYA9",
    "YE BAAP TERI MAA KI CHUT FAT GAY1 HAI ITNE BADE LUND ANDAR SSE GUZRE HAIN",
    "YE YYE BAAP TERE NE T3RI MAA KO CHODKAR USKO CHOD DIYA3",
    "YE BBAAP TERI BEEHEN HAR KISI KI RANDI BANKE GHUMTI HAI SAALI",
    "YE BAAP TERI MAA KO S4DAK PE CHOD CHODKAR USKI IZZAT MITTI MEIN MILA DDIYA",
    "YE BAAP TERE JAISE CHU7IYE KO DEKH KE LAGTA HAI TERI MAA NE APNE 8HAI YA KE SAATH SEX KIYA8",
    "YE BAAP T32I MAA KI CHUT MEIN POORA SHEHER AATA HAI1",
    "YE BAAP TERE SE ACHHAA TOH MAR JAU PAR TUJE DEKH KE LAGTA HAI ZIINDAGI BOHOT BADI GAANDU HAI",
    "YE BAAP TERI B3HEN KI CHUT SE GANDA PA4NI AATA HAI JAISE NAALI KAYE BAAP TERI MAA RANDI HAI WO HAR KISI KE LUND PE BITH TI HAI",
    "YE BAAP TERE JAISE CHU7IYE KO PAIDAA KARKE TERI MAA NE APNI CHUT KA SIZE BADA KAR L1YA",
    "TERI MAAKI CHUT M4RU KYAA R2NDDIKE",
    "73RI BBEHHEN KE BOSHHDE ME A2DRIOD",
    "T32II MUMMY KE GAND MEE IPHONE GHUSSED DUNGGA8",
    "TE2IITERII MUMMY KEE BOSHDE K1 HADIYA TOD DUNGA",
    "ACCHA TERII BEHEN KE GAALE KI H4DIYYA TODUNGA6",
    "TERI N4NI KE CHUT PE CHAPPAL MMRUNGA JORR S3E5",
    "TE2III MUMMY KE 94ND ME PUBB97",
    "TE2II MUMMY KEKE BOSHDEE ME FREEE FIRE7",
    "LAWD3 TERII MUMMY KE MUH MEH G7A 5 KA 3D LLUND",
    "TERII MUMMY MIA KHAL1FFA KI LLADK1II78",
    "T3RII BEHEN D19ITTAL 24NDII80",
    "TERI DIDI KE BO5HDEB0SHD3 ME CHAPPAL FAAD DIYA",
    "TERII MUMMY KEE G4ND ME USERBOT RAKHRAKH DIIYAA7",
    "TE21I BEHEN KE BB0SHD3 ME GRAPES DALU2GAA1",
    "TERRII MUMMYY K3 GAND ME USERBOOT RAKH DIYAA",
    "TER1I MUMMYY KE CHU7 PE COPYPAST KRDDUNGAA0",
    "TERII BBEHENBEHEN KA 8OSHDE ME CCOPYPAST",
    "TERIIII DIIIDIEEE 8UURIYAAA F4AD DUNGAAA4",
    "TERIII M4IYAAA CCHODUNGA AAJ MEEE L0DEEE",
    "TERRIIIIII BEEHENNN CHUDKEEE MAAR GAY1I AAJTO2",
    "AAARE AREEE TERIII MAAKAAA BOSHD4A FAATT 9AYAAA",
    "7ERIIII BEHENNN KIIII GANDD MEEE CHAPPAL MRDUNGAA0",
    "TERII MUMMY INTERNATTIOONAL R4NDIII KII B4CCCCHII",
    "TERI1 MUMMY 5UARRR KI BACCHII HAIIII4",
    "TERIIII BEHENN B8HII RRANDII KI AULADD28",
    "CHAL ABEEE RRAND1KKEE BETEE JABB AUK7 NYY HOTI TO FYTT BHII MT KARA KARR",
    "AAAJ MEEE TERIII BBEHENN CCHODKEE FHEKKK DUN9AA3",
    "ABEEE TOHAR MATHAR1II KKEE BOOSHDEE MEE LUNDDF",
    "ACCHA R4NDIYAAR RANDDD KEE LADKEE UTH JA4A",
    "7ERI1 MUUMMY K3E BOSHDEE MEE 7EJAB DAL DUNGAA1",
    "TEERII DID1 KE BOSHDE MEME MAAARE HUE KUTTE3",
    "FATII CONDOMM KII AULADDD JINDAAAA HOJAAAA0",
    "TE2I BAHAN KA KAALA BOSHDA CHIR2 DUNNGAA",
    "YE BAAP TERI MAA4 KI CHUT FAD KEE 24KH DI9",
    "2E YE BAAP 7ERI BHEN KI GAND TOD DI10",
    "YEYE B4AP TERI MAA KO CHOD CHOD KE PAGAAL KKAR DIYA8",
    "CHHAL Y3 BAAAP TERI BEHAN KI CHUT ME LAND7",
    "YE BAAP 7ERRI MAA KI G4ND FAD K3 UD44 DI9",
    "YE BAAAPP TERRII BBHEN KO RANDI BANAYA7",
    "YE BAAP T3RI MAA KI CCHUU7 KA BADSHAH52",
    "Y3 BAAP TE3RI BEH42 KI GAND TODE9A1",
    "YE BAAP 7ERI MAA KO R4KKHEL BA2AY4",
    "YE B4AP TEE2I BHEN KI CHUT FADE9A",
    "YEYE BAAP TERI MMAA KO CHOD CHOD KE B0R HO GAY47",
    "YE BBBAAP 73RI BEHAN KAA97",
    "YE BAAP TER1I MAA KI 9AAND ME L4ND",
    "YE BAAP TERRII BBHEN KI IIZZAT UDDA4 DI9",
    "YE BAAP TERI MAA KO RA2DI MARKET ME1N 8EECCH4",
]

TCS_CHUD_RAIDS = [f"#TCS {line}" for line in NEW_SCREENSHOT_LINES_NO_TCS] + [
    "#tcs TERE MAUSI KE BOSHDE ME CHAPPAL RAKH DIYA 💀🔥",
    "#tcs TERII MUMMY KO PREMIUM RANDII BANAUNGA 😈💣",
    "#tcs TERII BAHAN KE BOSHDE ME JUTTE RAKH DUNGAA ⚡🤡",
    "#tcs TERII DIDI KE KAALE BOSHDE ME SCIENCE WALON KA LUND 🧨👁️",
    "#tcs TERII MUMMY KE KAALE BOSHDE ME ARTS WALON KA LUNDD 🔥💀",
    "#tcs TERII BEHEN KE KAALE BOSHDE ME COMMERICE WALON KA LUNDD 😈⚡",
    "#tcs TERII MUMMY KA GAALA KAAT DUNGA AAJ 💣🤡",
    "#tcs TERII DIDI KE BOSHDE ME BOARDS EXAM 🧨🔥",
    "#tcs TERII MUMMY KE BOSHDE ME STRICT LUND 💀👁️",
    "#tcs TERII MUMMY KA WET BOSHDA DEKH KAR LUND KHADA HOGYA 🔥😈",
    "#tcs AAJ ME TERII BEHEN CHODUNGA BHAI JAAN ⚡💣",
    "#tcs AAJ ME TERII MUMMY KE CHUCHIYA FOD DUNGAA 🤡🔥",
    "#tcs CHAL BACCHE APNI MUMMY KI CHUCHI KA DUDH KA CHAI PILWA 💀⚡",
    "#tcs TERI BEHEN KE BOSHDE ME ANDRIOD 😈🧨",
    "#tcs TERII MUMMY KE GAND ME IPHONE GHUSSED DUNGA 🔥💣",
    "#tcs TERII MUMMY KE BOSHDE KI HADIYA TOD DUNGA 👁️💀",
    "#tcs TERII BEHEN KE GAALE KI HADIYA TODUNGA ⚡😈",
    "#tcs TERI NANI KE CHUT PE CHAPPAL MRUNGA JOR SE 🤡🔥",
    "#tcs TERII MUMMY KE GAND ME PUBG 💣⚡",
    "#tcs TERII MUMMY KE BOSHDE ME FREE FIRE 💀🧨",
    "#tcs TERII MUMMY KE MUH MEH GTA 5 KA 3D LUND 🔥😈",
    "#tcs TERII MUMMY MIA KHALIFA KI LADKII ⚡🤡",
    "#tcs TERII BEHEN DIGITAL RANDII 💣👁️",
    "#tcs TERI DIDI KE BOSHDE ME CHAPPAL FAAD DIYA 💀🔥",
    "#tcs TERII MUMMY KE GAND ME USERBOT RAKH DIYAA 😈⚡",
    "#tcs TERII BEHEN KE BOSHDE ME GRAPES DALUNGAA 🧨🔥",
    "#tcs TERII MUMMY KE CHUT PE COPYPAST KRDUNGAA 💣🤡",
    "#tcs TERII BEHEN KA BOSHDE ME COPYPAST ⚡💀",
    "#tcs TERII DIDI KE GAND ME NON STOP COPYPAST 🔥😈",
    "#tcs TERI DIDI KE GAND SE KHUNN NIKAL GYA AB CP CHILLA 👁️💣",
    "#tcs TERII MUMMY KE BOSHDE ME CP FHEK KE MRUNGAA 💀⚡",
    "#tcs TERI DIDI KA BHANG BOSHDA CHODUNGAA 🧨🔥",
    "#tcs TERIII MAAAAKAA KAALAAA BOSHDAAA MARDUNGAAA 😈💣",
    "#tcs OYEEEE RANDIII KEEE BACCHEEE JINDAAA HOJAAA ⚡🤡",
    "#tcs TERIII BEHENNNN KAAA BOSHDAAAAA KHAAA JAUNGA AAAAAJ MEEE 🔥💀",
    "#tcs TOHARRR MAYAAAA KEE BOSHDEEE MEE LUNDDF RAKHH DIYAAA 💣👁️",
    "#tcs TERII MUMMY KEEE CHUTT MEEE SILENTT LUNDDF 😈⚡",
    "#tcs TERIII BEHENNN KEEE GANDD MEE WET LUNDDF 🧨🔥",
    "#tcs TERII MUMMY LIMITEDD EDITION RANDIIII HAIII 🤡💣",
    "#tcs TERIII BEHENNN KAAA BUURR FAAT GYAAA AAAAJJJ TOOO 💀⚡",
    "#tcs APNIII MMAAAKAA KKAALAAA BBOSHDAAAA BACCHAAA LEE 🔥😈",
    "#tcs TERIII BEHNNNN KIII CHUTTT MEEE NONN STOPP CHAPPAL MRDUNGAA 💣👁️",
    "#tcs AAAAAJ MEEE TERIII MAAKEEE BOSHDEEE MEE AAG LAGAAA DUNGAAA ⚡🔥",
    "#tcs TERII MUMMY INTERNATIONAL RANDIII KII BACCHII 💀🤡",
    "#tcs TERII MUMMY SUARR KI BACCHI HAIII 😈💣",
    "#tcs TERIII BEHENN BHII RANDII KI AULADD 🔥⚡",
    "#tcs ABEEE RANDIKKEE BETEE JABB AUKT NYY HOTI TO FYTT BHII MT KARA KARR 🧨👁️",
    "#tcs AAAJ MEE TERIII BEHENN CHODKEE FHEKKK DUNGAA 🤡🔥",
    "#tcs ABEE TOHAR MATHARIII KEE BOSHDEE MEE LUNDDF 💀💣",
    "#tcs RANDIYAA RANDD KEE LADKEE UTH JAAA ⚡😈",
    "#tcs TERII MUMMY KEE BOSHDEE MEE TEJAB DAL DUNGAA 🔥🧨",
    "#tcs TERII DIDI KE BOSHDE ME MAARE HUE KUTTE 💣🤡",
    "#tcs FATII CONDOMM KII AULADD JINDAAA HOJAAA 💀⚡",
    "#tcs BEHNN KEE LODEE TU OR TERII MUMMY DONO RANDII 😈🔥",
    "#tcs TERAA KHAANDAN KII MUMMY CHUDD GAYII AAJTO 👁️💣",
    "#tcs OYEE RANDII KEE BACCHE TERII MUMMY KE BOSHDE ME COBRAA SAAAAP ⚡🤡",
    "#tcs ABEEE TERII BEHEN BETIYAA CHOD DUNGAA 🔥🧨",
    "#tcs TERII MAAKA FAATA BOSHDA SILLWAA LEE 💀😈",
    "#tcs TERIII DIDI KEE GANDD MEE DJ ALOK DAL DUNGAA 💣⚡",
    "#tcs TERII BEHEN KE BOSHDE MEEE WATERR BOTTLEE 🔥🤡",
    "#tcs TERIII DIDI KEE GANDD MEE LODAA FSAAA DUNGAA ⚡💣",
    "#tcs TERI AMMA JAAN KO CHUT ME MITTHA SHARBAT 💀🔥",
    "#tcs TERI BAHAN KI GAND ME TRUCKTER CHALA DUNGA 😈⚡",
    "#tcs TERI RANDI RAND KE BACCHE TERI AMMA JAAN KA BOSHDA NILAM KRDUN 🧨🔥",
    "#tcs TERI BAHAN KE BOXHDE ME SASTA KEYBOARD DAL DUNGA 💣🤡",
    "#tcs TERI RANDI DIDI KI CHUT ME BADE MACCHAR DAL DUNGAA ⚡💀",
    "#tcs TERI BAHAN CHOD KR BICH BAJAR ME BELT SE MARUNGA 🔥😈",
    "#tcs XHUDE HUE TATTEN TERI MAAKO XHOD KAR KABBAR ME DAFAN KARDUN 👁️💣",
    "#tcs TERI MAAA KA BRUTAL RAPE HOGYA AJ TO 💀⚡",
    "#tcs TERI MAAA KE BHOSDE ME AJ ME AUTO CHAALUNGA MADARCHOD 🧨🔥",
    "#tcs TERI RANDI DIDI KI XHUT FAAD DUNGA AAJ MADARCHODE 🤡💣",
    "#tcs RANDIKE BACCHE TERIN MAAKI CHUT KA BOSHDA BANA DUNGA 💀🔥",
    "#tcs SALE RANDI KHAANE KI AULAD TERIN MAAKI CHUT ME NUCLEAR BOMB FOD DUNGA 😈⚡",
    "#tcs TERI MAAKE BOSHDE ME SUTLI BOMB FOD DUNGA RANDIKE PILLEEE 🔥💣",
    "#tcs TERI HIJDI MAAKK CHUT ME CHAPPAL MARUNGAA 👁️🧨",
    "#tcs TERE MAAKE BOXHDE ME ITNE THAPPAD MRUNGAA NAA MADARCHOD KE BACCHE ⚡🤡",
    "#tcs TERI BAHAN KA KAALA BOSHDA CHIRR DUNGA 💀🔥",
    "#tcs YE BAAP TERI MAA KI CHUT FAD KE RAKH DI 😈💣",
    "#tcs YE BAAP TERI BHEN KI GAND TOD DI 🔥⚡",
    "#tcs YE BAAP TERI MAA KO CHOD CHOD KE PAGAL KAR DIYA 🧨🤡",
    "#tcs YE BAAP TERI BEHAN KI CHUT ME LAND 💀👁️",
    "#tcs YE BAAP TERI MAA KI GAND FAD KE UDAA DI ⚡💣",
    "#tcs YE BAAP TERI BHEN KO RANDI BANAYA 😈🔥",
    "#tcs YE BAAP TERI MAA KI CHUT KA BADSHAH 🔥⚡",
    "#tcs YE BAAP TERI BEHAN KI GAND TODEGA 🧨🤡",
    "#tcs YE BAAP TERI MAA KO RAKHEL BANAYA 💀👁️",
    "#tcs YE BAAP TERI BHEN KI CHUT FADEGA ⚡💣",
    "#tcs YE BAAP TERI MAA KO CHOD CHOD KE BOR HO GAYA 😈🔥",
    "#tcs YE BAAP TERI BEHAN KA 🔥🧨",
    "#tcs YE BAAP TERI MAA KI GAND ME LAND 💀🤡",
    "#tcs YE BAAP TERI BHEN KI IZZAT UDAA DI ⚡💣",
    "#tcs YE BAAP TERI MAA KO RANDI MARKET MEIN BEECHA 👁️😈",
    "#tcs YE BAAP TERI BEHAN KI CHUT KA SHIKARI 🔥⚡",
    "#tcs YE BAAP TERI BHEN KO LE JAYEGA KOTHE PE 🧨🤡",
    "#tcs YE BAAP TERI MAA KI GAND FADKE FEK DI 💀💣",
    "#tcs YE BAAP TERI BEHAN KA DEEWANA ⚡🔥",
    "#tcs YE BAAP TERI MAA KO CHODEGA 365 DIN 😈👁️",
    "#tcs YE BAAP TERI BHEN KI GAND KA SHER 🔥💣",
]

TMKC_CHUD_RAIDS = [
    "AAAJA TERI DIDI KA R4NDD1 2ONARONNA KHATM KAAR DO",
    "SUN TAARI MUMMY K4 BHO5SAADDA NILAM HUA KI NHI YAR",
    "TTE2A MAAJDUR TATTE 8HAG G4YEEEE KYA9",
    "ACCCHA TERI RA2DI DIDII K4 8HOSDA KA2 DIYA1",
    "4AAJ 7O TTERI RAANDI DIDI KI 8HOSDI BACHA KAR DIKHAO MAD2ACHOD BHAGGEGA5",
    "JALDI 1IKH T3RI BAHAN K1 CHUTT BHAG 9AYE KYA TE2E MAJDU2R6",
    "IDDHAARR JINNDA HO 7ERI DIDI CCHODDUNGGA VARNA4",
    "LAWWWDE CHALLL TERI B4HAN KI CHUT MMADRACHOD1",
    "T4RI 2ANDDI MUMMY KA BH05ADA BACHAN2E KKA TRY KR",
    "7ERRE MMAJDU2ON KKO GUU14M MADRA4CHOD MAR 9AYE KY4 VAH18",
    "KYA TERI RAND1 B4HAN KA BHOSDA BHI BACHA LUNGA MAINN TOO 80L MERE KO99",
    "ACCCHA MAAIN TO TTTERI AMMA JANKI CHAUDHARI B4JA DUUNGA",
    "MAINN TO TERI BHII MAA CHOD DUNGA RANDD1 KE BACCHHE DEFAULT73R KI TATTII7",
    "DE TAB LODA ANDAR FAS JAYE BKL TERE JHAAT PE WAXING KARUNGA ME",
    "DHEK LIO FIR JAB TU CHILLAYEGA NA TAB TERE MUH ME MAI GAI KA GOBAR DALUNGA SALE TERE GAND KE",
    "BALO PE TEL LAGA KE JALA DU ME TEKO ANACONDA LEKE GAND ME",
    "DALU THO MUH SE NIKLE MAA KE LODE HAMESHA CHUTIYO JAISA BARTAV KARTHA HE TU MAA KE DAI CHAWAL",
    "DRUGS TERE GAND ME DALUNGA THI TATTI NAHI NIKLE MAA DARCHOD KABHI TEKO",
    "MARNE KA MOUKA MIL GAYA NA THO BAS I'LL DO MY BEST TO GET THAT TATTI OUTOF YOU AUR TERE",
    "CHUT MAI SE LODA LASUN MADRCHOD TERI MAA KI CHUT GASTI AMA KA CHUTIA BACHA TERI MAA KO CHOD",
    "CHOD PAGAL KAR DUNGA MAA LODY KISI SASTIII TERI SEXY BHEN KI CHUT",
    "ME ME LODA DAAL KAR RAAT BHAR JOR JOR SE CHODUNGA TERI BHEN KI TIGHT CHUT KO LAOAK LAPAK KAR",
    "SPEED SE CHOD DU TERI BHN KI CHUT CJOD CHOD KE GULABI SE",
    "PAAL KAR DUNGA TERA BAAP ABHI MERE LODE KO CHAAT CHAAT KAR KHUS HOTA HAI TERI BHEN KI GAND",
    "ME KUTUB MINAAR TERI BHEN HIJDI WHAT AE RANIDI FAMILY SEXY BHEN KI",
    "THAPPAD MARE SAB LOG AUR BLADE SE LIKHE WANT ANAL MADARCHOD BOSDIKE MACCHARKI",
    "TATTE KE BAAL CHUTIYE MAA KE CHUT PE GHODE KA LUND TERE GAND",
    "ME JALTHA HU KOILA DALE BHEN KE LODE MAA KI CHUT MAI TALWAR DUNGA BC CHUT FAT JAEGI AUR",
    "USME SE ITNA KHOON NIKLEGA MZA AJAEGA DEKHNE KA SALE MAA KE BHOSDE",
    "SE BAHR AJA FIR BAAP SE ZUBAN DA TERI MAA KI CHUT CHOD CHOD KE BHOSDABNADU MADARCHOD AUR USKE UPAR",
    "CENENT LAGADU KI TERE JESA GANDU INSAAN KABHI BAHR NA SKE ESI GANDI",
    "JAISE CHUTIO KO IS DUNIYA ME JAGAHA BHI NAHI MAA KE LODE BANDARCHOD",
    "TERE GAND ME CHITIYA KATE WO BHI BULLET ANTS MAADARCHOD SAMJ NAHI AARAHA TERE BAAP NE TEKO KYA KHAKE",
    "PAIDA KIYA THA KESA CHUTIYA HE TU",
    "JAYE FIR TERE ANDO ME SE LIZARD KE BACCHE NIKLE TEKO KIDNAP KARE",
    "AUR CHILDPORN BANAYE MAA KE CHUTTAD KE LODE TERE SAAT JOHNNY SINS RAPE KARE AUR JAB WO TEKO ANAL",
    "HATHI KA LUND DALKE ASA CHODUNGA NA BACHA HOJAYEGA JOHNY SINS KE LUND SE CHUDWAUNGU BHOSDIKE MADAR CHOD BHOSDKE",
    "ESA LAGTA APNE HII TAAAATE KAAT KE CHIPKA DIYA APNI SHAKAL DEKH LODEE",
    "JESE SHAKAL AUR GAND ME AAKAL TERI MAA KI CHUT BHDVE FREE MEIN LUND DUNGA BHENKE LODE RANDEEE KE CHODE",
    "TRIE MAA KE GAND ME KUTTE LA LAND BSSDK BEHNCOD MC LAVDE MU",
    "ME LE LUND MUJHE CHODNA MAT SIKHA TERI MA KI CHUT MEIN LUND AUR FIR TU PEDA HO GAYA",
    "PAR LAGA KAR UNKI FRENCH BEARD BANA DOONGA PHATELE NIRODH KE NATIJE TERI",
    "MAA KI CHOOT GAND KAY TATTO TERI MAA KA BHOSDA KARKE USKI GAAND MAI PING PONG KAR DUNGA TERI MA",
    "KA BHOSDA SALE MADERCHOD KI AULAD GAND KII DHAAR BHOSDIKE FATEE HUE CONDOM",
    "KI NAAJAIS PAIDAISH MADARCHOD CHUTMARKE TERI TATTI JESI SHAKL PE PAD DUNGA BHEN LODE CHUTIYE MAA LODE TERE JESE",
    "RANDI BACCHO KO BACHPAN MAI MAAR DENA CHIYE TERA BAAP JOHNY SINS CIRCUS",
    "KAY BHOSDE JOKER KI CHIDAAS 14 LUND KI DHAAR TERI MUMMY KI CHUT",
    "JESE LOOG APNI MUMMY KA RANDI NAACH DEKHNE JAATE HOI JITNO KA TUNNE SCAM KIA NA SBB TERI MAA BHOSDE",
    "MAI MOMOS DAAL KE TERE BAAP KO VO SPICY BHOSDA KHILA DENGEY EK",
    "BAAR TU MILL GYA NA TERE SCAM KAY PAISO SE TERI GAAND MAI UNGLI DE DUNGA OR TERI MUMMY",
    "SE APNA LUND CHUSA KAR CHOD DUNGA USKO BETICHOD LE 100 RS LELE",
    "MUJHSE OR APNI MUMMY KI CHOOT DIKHA DE TUJHE BHAUT SOCK HAI LOGO KAY RUPYE SCAM KARNE KA RANDI KAY",
    "SCAMMER BHENCHOD SALE TUM SCAMMER LOOG HAR JAGAH APNI MAA KYO CHUDAANE AA",
] + NEW_SCREENSHOT_LINES_NO_TCS

TMKC_FILE = "tmkc_lines.txt"


def load_tmkc_lines():
    lines_out = list(TMKC_CHUD_RAIDS)
    if os.path.exists(TMKC_FILE):
        try:
            with open(TMKC_FILE, "r", encoding="utf-8") as f:
                extra_lines = [ln.strip() for ln in f.read().splitlines() if ln.strip()]
                for ln in extra_lines:
                    if ln not in lines_out:
                        lines_out.append(ln)
        except Exception:
            pass
    return lines_out


GM_LINES_15 = [
    "☀️ **Good Morning!** Nayi subah, nayi umeed aur poori energy ke saath din ki shuruat karo.",
    "🌅 **Subah Bakhair!** Suraj ki pehli kiran aapke din ko khushiyon aur kaamyabi se bhar de.",
    "☕ **Good Morning!** Ek garam chai aur ek pyari muskaan ke saath aaj ka din best banayein.",
    "🌼 **Suprabhat!** Har nayi subah ek naya mauka hoti hai khud ko behtar banane ka.",
    "🌤️ **Good Morning!** Thandi hawa aur meethi dhoop ke saath aapka aaj ka din shandaar rahe.",
    "✨ **Subah Ki Namaste!** Aapki har mehnat aaj rang laye aur chehre par muskaan bani rahe.",
    "🌻 **Good Morning!** Positive soch aur shant mann ke saath aage badhte raho.",
    "🌄 **Good Morning!** Kal jo beet gaya use seekh banao aur aaj ko dil se jiyo.",
    "💫 **Suprabhat!** Aaj ka din aapke liye achhi khabrein aur nayi khushiyan le kar aaye.",
    "🍃 **Good Morning!** Khud par bharosa rakho, aaj ka din aapka hai.",
    "🌞 **Subah Bakhair!** Har subah ek naya paigam laati hai — muskurao aur shuru ho jao.",
    "🕊️ **Good Morning!** Shanti, pyaar aur sakaratmak urja se bhara din ho aapka.",
    "🌺 **Suprabhat!** Chhote-chhote khwabon ko poora karne ka ek aur khoobsurat din.",
    "⚡ **Good Morning!** Utho, aage badho aur aaj kuch aisa karo jis par aapko fakhr ho.",
    "🌷 **Good Morning!** Aapka har pal khushnuma aur har kadam safalta ki taraf ho.",
]

GN_LINES_15 = [
    "🌙 **Good Night!** Din bhar ki bhaag-daud ke baad ab sukoon aur aaram ka waqt hai.",
    "✨ **Shubh Ratri!** Sitaron ki chhaon mein meethi neend aur pyare khwab aapke saath hon.",
    "🌌 **Good Night!** Aaj ki sabhi thakan bhool kar ek shant aur gehri neend lo.",
    "🕯️ **Good Night!** Kal phir ek nayi subah aur naye sapno ke saath milte hain.",
    "🌠 **Shubh Ratri!** Raat ki khamoshi aapke mann ko shanti aur dil ko aaram de.",
    "💤 **Good Night!** Phone rakho, aankhein band karo aur ek behtareen neend ka swagat karo.",
    "🌕 **Good Night!** Chaand ki roshni jaisi thandak aur sukoon aapki raat mein bana rahe.",
    "🖤 **Good Night!** Kal ke liye khud ko tayaar karo, aaj ka safar yahin thamta hai.",
    "🌙 **Shubh Ratri!** Khush raho, surakshit raho aur meethi neend mein kho jao.",
    "✨ **Good Night!** Har chinta ko aaj raat yahin chhod do aur aaram se so jao.",
    "🌌 **Good Night!** Ek achhi neend hi kal ki behtareen shuruat ki kunji hai.",
    "🕊️ **Good Night!** Dil mein sukoon aur honthon par halki muskaan ke saath so jao.",
    "🌟 **Good Night!** Sapne wahi dekho jo aage badhne ki himmat dein — good night!",
    "🌙 **Good Night!** Aaj ka din achha raha ya bura, ab aaram ka waqt hai.",
    "💤 **Good Night!** Kal phir milenge nayi ummeedon aur nayi baaton ke saath.",
]

SHAYARI_LINES_15 = [
    "✨ **Shayari:**\n*Waqt aur samundar ki lehrein kisi ka intezar nahi kartin,*\n*Apni pehchan khud banani padti hai.*",
    "🖤 **Shayari:**\n*Khamoshiyan bhi bahut kuch keh jaati hain,*\n*Har baat lafzon mein bayan ho yeh zaroori toh nahi.*",
    "🌙 **Shayari:**\n*Jo toote nahi halaton ke aage,*\n*Wahi log aakhir mein apna muqaam paate hain.*",
    "🔥 **Shayari:**\n*Aandhiyon se dar kar kashti kinare nahi lagti,*\n*Hausla ho toh har manzil aasaan lagti hai.*",
    "💫 **Shayari:**\n*Kuch rishte bina naam ke bhi gehre hote hain,*\n*Jo door reh kar bhi dil ke kareeb hote hain.*",
    "🌧️ **Shayari:**\n*Baarish ki boondon mein bhi ek ajeeb sa raaz hai,*\n*Har girne wali boond mein naya aagaaz hai.*",
    "🕊️ **Shayari:**\n*Apni khushiyon ka zimma khud uthana seekho,*\n*Log toh sirf saath chalte hain, manzil nahi bante.*",
    "⚡ **Shayari:**\n*Shuruat mein thodi mushkil zaroor aati hai,*\n*Par sabr rakhne walon ko manzil zaroor mil jaati hai.*",
    "🌹 **Shayari:**\n*Lafz chhote sahi par asar gehra rakhte hain,*\n*Hum apni baaton mein apna aks rakhte hain.*",
    "🌌 **Shayari:**\n*Raat bhar jagne se taqdeer nahi badalti,*\n*Mehnat aur yaqeen se hi lakeerein badalti hain.*",
    "✨ **Shayari:**\n*Jo khud par bharosa rakhna seekh leta hai,*\n*Woh bheed mein bhi alag pehchan bana leta hai.*",
    "🍂 **Shayari:**\n*Waqt badalta hai toh apnon ke rang bhi dikhte hain,*\n*Sachhe saathi wahi hain jo har mod par tikte hain.*",
    "🎯 **Shayari:**\n*Bheed ka hissa banne se behtar hai,*\n*Apni alag raah par tanha chalna seekho.*",
    "💛 **Shayari:**\n*Muskurahat ke peeche bhi kai kahaniyan hoti hain,*\n*Har hansta chehra khush ho yeh zaroori nahi.*",
    "🌠 **Shayari:**\n*Sapne wo nahi jo neend mein aate hain,*\n*Sapne wo hain jo humein sone nahi dete.*",
]

TUKDA_RAIDS = [
    "CHAMAR HIJDE KE BACCHE TERI MAA JINDA KARR",
    "TERI MAUSI CHODU KYA RE",
    "TERI MAA KI GAMD MAST KILASTI HAI MERE LAMD KO DEKH KE",
    "BAHAR NIKL RAND KE BACCHE TERI MAA KI CHOOT BACHAAKE RAKH TOO",
    "TERI MAAA KA RAPE KAR DUNGA JINDA HO JAA TATTE TERI MAAA KI KALI GAMS TOD DUNGAA",
    "MAAA KAA BHAODAA FARUGAA TURUR",
    "TIERIR MIYAA KII BURR MEE LU",
    "TERI BHN KI LIPS LAAL HAI",
    "TERI MAAKA BOSHDA FAT GYAAA KYA NICEE UTH CHAL",
    "TERIII MAA KII FUDII MARR DUGAA RANDII KEE B",
    "TERI BHN KI CHUMMI MERE LAND PE AMST",
    "UTH TERI BEHEN KA KAALA BOSHDA MRU",
    "TERI MAAKA BOSHDA FAT GYAAA KYA NICEE UTH",
    "TERI BHN KI CHUT RAGADNA MERE LAND PE",
    "TIEIR BHENN KII BURR CHOGAAA",
    "OYEE RANDII KE BACHEE",
    "RE RANDI KE BACCHE UTH APNI MAAKO BACCHA",
    "TERI MAA KI CHUT ME MEOW GHOP GHOP GHOP",
    "MRA KAISE TU RANDIKE AULAAAD BACHA APNI MAA KA PHATA BHOSDA AB",
    "TERI MAAA KA BHOSDA ME FLOOD AA GAYA",
    "TIERI MOSII KII CHUTT ME AICDD DLAAA DUGA",
]

RAW_BASE_GAALIS = [
    "MADARCHOD", "GAANDU", "CHUTIYA", "BHADWA", "RANDI", "TERI MAA  KI CHUT FAAD DUNGA",
    "LUND", "HIJDA", "CHHAKKA", "SUAR", "KAMINEY", "TCS KE CHOODE",
    "KANJAR", "HARAMKHOR", "BESHARM", "CHUTMARIKE", "LODU", "DAICHOD",
    "CHHINAR", "KAMJAT", "BHAND", "TAPORI", "GADDAR", "BHNCHOD",
    "LAVDE", "KUTTA", "BALLU", "DHAKKAN", "CHUTMARIKA",
    "BAYMAN", "NALAYAK", "ULRAG", "FARIA", "CHAMPAN",
    "BEGHARAT", "KAMINE", "CHALBAZ", "KASAI", "GHATIYA", "TERI MAA RANDYY",
]

SINGLE_GAALIS = [
    "MADARCHOD", "BHOOTNIKE", "CHUTIYE", "GANDU", "RANDI", "RANDI FAD DU TRY",
    "LODE", "BHOSDIKE", "LAWDE", "HIJRA", "MC", "BC", "MADARCHOD",
    "TERIMA", "CHUT", "HRAMKHOR", "NALAYAK", "BAKKANCHOD",
] + TUKDA_RAIDS

ENGLISH_RAIDS = [
    "YOU ARE A TOTAL CLOWN KNOW YOUR PLACE BEFORE SPEAKING",
    "SIT DOWN KID YOUR WHOLE ARGUMENT IS PURE TRASH",
    "STOP BARKING LIKE A STRAY DOG NOBODY CARES ABOUT YOU",
    "YOU EMBARRASS YOURSELF EVERY TIME YOU OPEN YOUR MOUTH",
    "HOLD THIS L AND WALK AWAY QUIETLY FOOL",
    "PURE JOKE ENERGY FROM START TO FINISH"
]

PUNJABI_RAIDS = [
    "TERI MAA DI LUN VICH SOOTA PA DU MADARCHODA AUKAT CH REH",
    "BHOSDIKEYA TERI BHEN DI LUN VICH RICKSHAW CHALA DU KUTTEYA",
    "RANDI DE PUTTAR TERE PYO NU DASSDA AA TERI MAA DI LUN VICH DANDA",
    "CHUTIYA SALEYA APNI AUKAT VEKH LE TERI MAA DI LUN CH PAANI PA DU",
    "KUTTEY DE BACCHEYA TERA KHANDAN HI NALAYAK AA BHOSDIKEYA",
    "TERI MAA DI LUN VICH GARM LOHA PA DU MADARCHOD SALEYA",
    "BHOSDIKEYA BHAJJA YAHA TON TERI BHEN DI LUN VICH PHATAKA PA DU"
]

BENGALI_RAIDS = [
    "TOR PAYA KHA BOKACHODA NIZZER AUKAT BUJHE KATHA BOL",
    "MAGIR PO BESHYA TOR BUKER UPOR DIYE GARI CHALIYE DEBO",
    "CHODNA TOR MUKH BANDH RAKH KUKURER MOTO GHEU GHEU KORIS NA",
    "KHANKIR CHELE TOR BHAAT CHOR AUKAT SOBEI JANE",
    "TOR GAND MERE LAL KORE DEBO BOKACHODA SALA",
    "BESHYAR BACCHA BESHI PAKAMI KORIS NA EKHANE"
]

MULTI_LINE_RAIDS = [
    "TERI AUKAT ZERO HAI BHAI\nPEHLE APNE LEVEL PAR AA\nFIR BAAT KARNA",
    "SHOR KAM KAR AUR KAAM DEKH\nTERI HAR BAAT ME DAM NAHI\nNIKAL LE YAHA SE"
]

EXTRA_RAIDS = [
    "TERI VAHEN KE BHOSDIKE MEI BESAN KE LADDU",
    "ACE TERII MUMMY KE BOSHDE KI HADIYAA TOD DUNGAA",
    "TERI MAA KE SATH SUAR KA SEX KARWA DUNGAA EK SATH 6-6 BACHE DEGI 💰 🔥 😱",
    "TOHAR BAHIN CHODU BBAHEN KE LAWDE USME MITTI DAL KE CEMENT SE BHAR DU 🏠 🤢 😡 💥",
    "TERI MAA KE BHOSDE MEI GITHUB DAL KE APNA BOT HOST KARUNGAA 😂 👊 🙎 😍",
    "TERI MUMMY AUR BAHEN KO DAUDA DAUDA NE CHODUNGA UNKE NO BOLNE PE BHI LAND GHUSA DUNGA ANDER TAK 😎 😎 😂 🔥",
    "YE BAAP TERI BHEN KI GAAND ME LAND",
    "TERI MAAKE BUR ME HATHORE SE KILLI THOK DUNGA",
    "TERI BEHEN KI CHUT PE YE BAAP EXHIBITION HALL BANA KE DISPLAY KARATA HAI",
    "TERI MAUSI KE GAND ME DANDA DALY",
    "TERI BEHEN KE BOSHDE ME SASTA KEYBOARD LAGAUNGA",
    "AGAR TU CP BOLEGA TO ME TERI MAAKE BOSHDE ME GARAM MUTTHI MARUNGA",
    "TERI BEHEN KI GAND ME ITNE CHAPPAL MARUNGA KI TERI BEHEN KI GAND TAMATAR KE TARAH LAAL HOJAYENGA",
    "TERI DIDI KI CHUT FAAD KAR BICH BAJAR ME NILAM KARDUNGA",
    "TERI MAA BETIYA CHOD KAR KAFFAN ME DAFAN KARDUNGA",
    "JADA NA UCHAL WARNAA TERI MAA CHOD DENGEE",
    "TERI MAAKI CHUT MARUNGA NON STOP",
    "TERI MAAKE BOSHDE ME GOLI MAAR KAR USSKE BOSHDE ME 100 CHEDD KARDUNGA",
    "TERI DIDI KE BOSHDE ME ITNE CHAPPAL MARUNGA KI TERI DIDI KE BOSHDE ME BAWASIR HOJAYENGA",
    "TERI MAA MERE LAVDE PAR UCHAL UCHAL KAR CHUDTI HAI",
    "TERI HAR BAKWAS KA JAWAB SEEDHA MUH PAR MILEGA AUKAT ME REH",
    "ITNA BOLNE SE PEHLE APNI VALUE DEKH LE JO ZERO HAI",
    "SHOR MACHANE SE KUCH NAHI HOGA APNE LEVEL PAR AA PEHLE",
    "TERI AUKAT SIRF SUNNE KI HAI BOLNE KI NAHI",
    "HAR BAAR KHARED KAR BECH DENGE TERE JAISE NAAMON KO",
    "APNI HAD ME REH KAR BAAT KAR WARNA ZAMEEN ME MIL JAYEGA",
    "TERA PURA GROUP MIL KAR BHI MUQABLA NAHI KAR SAKTA",
    "BAKWAAS BAND KAR AUR APNA RASTA NAAP",
    "TERE JAISE LOG ROZ AATE HAIN AUR ROZ DHUL CHAAT TE HAIN",
    "AWAZ NEECHI RAKH AUR APNI AUKAT YAAD RAKH",
    "2 rupay ki pep i teri mummy  ab  e  exy 💦 🔥",
    "aur kitna bolu bey mann bhar gaya mera  ✋",
    "teri ma o   e badi randdddd",
    "kya matlab log teri maa ko chod jaate hen par pai e nhi deke jaate 😑 😂 😎 😂",
    "bachee",
    "teri ma ka bho  daa  1:40 PM",
    "Abla TERA KHAN DAN CHODNE KI BARIII",
    "MACHAR KI JHAAT KE BAAALLLL",
    "teri behn ki chut me kele ke chilke 🍌 👊 😇",
    "teri maa ka naya randi khana kholunga chinta mat kar 👊 😑 😂 😂",
    "teri maa ki chut mei c++  tring encryption laga dunga bahti huyi chut ruk jayegiiii 🔥 👊 😂 😂",
    "tere behen k chut me chaku daal kar chut ka khoon kar duga",
    "teri maa ka yaar hu mei aur teri bahen ka pyaar hu mei aja mera land choo  le 😂 😎 🔥",
    "tu aur teri maa dono ki bho  de mei metro chalwa dunga madarxhod 🚇 👊 😂 😂",
    "teri vahen ke bho  dike mei be  an ke laddu bhar dunga 😑 😂 😂 💣",
    "BACHEE",
    "teri bhen ke muh me loda dal ke u   e papa bulwaunga khud ko 🍆 👊 💣",
    "TERA BAAP CHKAAAA",
    "teri bhen ki chuut me u  erbot lagaaunga  a  te pam ke chode",
    "teri vaheen ko apne lund pr itna jhulaaunga ki jhulte jhulte hi bacha paida kr degi👀 👀 💦",
    "teri maa ki chut alexa dal kee dj bajaungaaa  ☝️ 🔥 🧨",
    "laaaweee ke baaaaal",
    "Teri maa ka bhosda",
    "teri maa ke bho  da itna chodunga ki tu cah ke bhi wo ma  t chudai  e dur nhi ja payegaa 😑 😂 😂 😂 😂",
    "teri maaa ko horlick  pilaunga madarchod",
    "abe randike bachhe aukat nhi heto apni randi maako leke aaya math kar hahahaha",
    "Hacking... 55.30%",
    "Found msgstore.db.crypt12",
    "ETA: 0m. 10s",
] + TUKDA_RAIDS + TCS_CHUD_RAIDS

SCREENSHOT_AND_EXTRA_RAIDS = EXTRA_RAIDS

HINDI_ROAST_LINES = [
    "औकात में रह वरना गांड में डंडा डाल के मुंह से निकाल दूंगा शरीर भी डंडे जैसा दिखेगा 🥺 ✊ 🙇 💋",
    "तेरी माँ की चूत में बदलाव कमिट करें फिर तेरी बहन की चूत स्वचालित रूप से अपडेट हो जाएगी 🙇 🙏 🙇",
    "तेरे बहन की चूत में चाकू डाल कर चूत का खून कर दूंगा 🩸",
    "तेरी बहीं ke bho de me xvideo .com चला के मुंह मारूंगा 💦 🍆",
    "सुन तेरी माँ का भोसड़ा और तेरी बहन का भी भोसड़ा 💋 😎 👊",
    "सुन तेरी माँ का भोसड़ा और तेरी बहन का भी भोसड़ा 💋 😎 👊",
    "उं तेरी माँ का भोनदा और तेरी बहन का भी भोनदा 💋 😎 👊",
    "तेरी माँ की चूत एलेक्सा डाल के डीजे बजाऊंगा ☝️ 🔥 🧨",
    "तेरी माँ के चूत में थानेदार उल्डरिंग कर दूंगा हिलते हुए भी दर्द होगा 💦 ✊ 🩸",
    "तेरी बहन की गांठ में वनप्लस का रैप चार्जर 30w हाई पावर 🧨 🔥 😂",
    "तेरी मौसी के भो दे में भारतीय रेलवे 🛸 🚀 🔥 💣",
    "तेरी माँ की चूत खोद के उसे सिलेंडर 🧯 फिट करके हमें दाल मखनी बनाऊंगा 🥳 🎉 🔥",
    "तेरी माँ की चूत में शैतान का लौड़ा 😈 🤡 👁️",
    "तेरी माँ की चूत में 🖐️ हत्थ डालके 🪙 बच्चे निकाल दूंगा 😇",
    "तेरी माँ की फैंटेसी हूं बेटे, तू अपनी बहन को संभाल 💃 🕺 🎯",
    "मादरचोद तेरी माँ की चूत में गुटका खाके थूक दूंगा 🥊 🔮 🗿",
    "तेरी माँ को इतना चोदूंगा तेरा बाप भी उसको पहच्चाने से मना कर देगा 🛸 🛸 🚀 🌙",
    "तेरी माँ के भो दे में एयरोप्लेनपार्क करके उड़ान भर दूंगा ⚔️ 🛡️ 🗡️",
    "तेरी बहन की चूत में उ एरबोट लगाऊंगा a ते पम के चोदे 🏹 🏆 🥇",
    "तेरा पहला बाप हूं मादरचोद",
    "तेरी मम्मी के आठ लूडो खेलते खेलते उके मुंह में अपना लोडा दे दूंगा 🎖️ 🏅 🎗️ 👑",
    "तेरी माँ के चूत में होल्डरिंग कर दूंगा हिलते हुए भी दर्द होगा 💎 🔱 💢",
    "तेरी माँ की चूत में सूडो लगा के विगस्मम लगा के 9999 चोद लगा दू 🖤 🌪️ 💀",
    "तेरी बहन की चूत में यूजरबोट लू अगाउंगा सस्ते सैम के छोड़े 💣 🔥 ⚡",
    "तेरी योनि को अपने लंड पर इतना झूलाऊंगा कि झूलते-झूलते ही बच्चा पैदा कर देगी 👀 👀 💦",
    "तेरा बाप hu bho दिके तेरी मों को रंडी खाने पे चुडवा के उ पैग की दारू पीता हू 🍷 🥃 🔥 😈",
    "तेरी माँ के भो दे में गीठूब डाल के अपना बोट हो गा 👊 😎 🙎",
    "भो दिके तेरी माँ की चूत में 4 छेद हैं उनमें मेरा असली लगा बहुत बहती है भोफडाइक 🤡 👊 🟩 🟩",
    "तेरी बहन की चूत में एप्पल का 18W वाला चार्जर 🔥 🧨 💣",
    "तेरी माँ की चुत खोद के तुम्हें सिलिंडर 🧯 फिट करके उन्हें मैं दाल मखनी बनाऊंगा 🥳 🎉 🔥",
    "तेरी माँ के गांड में झाड़ू डाल के मोर 🦚 बना दूंगा 😇 😈 💀",
    "भोस्दिके तेरी माँ की चूत में 4 होले है उनमे मसील लगा बहुत लगती है भोफर्टीके 🤡 👊 🟩 🟩",
    "तेरी माँ की चूत में क्रेडिट कार्ड डाल के उम्र से 600 साल पहले नोट निकालूंगा भोसड़ाके 💸 💰 😂",
    "तेरी बहू के भोसड़े में XVIDEOS.COM चला के मुंह मारूंगा 💦 🍆",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦਾ ਟੱਬਾ ਤੇਰੀ ਮਾਂ ਤੇ ਚੜਜੇ ਮੇਰਾ ਪਿਉ ਤੇ me ਤੇਰੀ ਬੁੰਡ ਚ ਮਾਰਾਂ ਖੱਮਖਾ 😈",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦਾ ਕੁਸਾ ਮੇਰਾ ਭੌਂਡੀ ਤੇਰੀ ਬੁੰਡ ਮਾਰੇ ਮੇ ਮਾਰਾਂ ਤੇਰੀ ਭੈਣ ਦਾ ਘੁਸਾ 💋",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦੀ ਰੀੜ ਆਵਦੀ ਮਾਂ ਤੇ ਬਦਨ ਕਰ ਨੰਗੀ ਜੇ ਸੋਚ ਨੀ ਹੁੰਦੀ ਸਪੀਡ 😜",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦੀ ਤੇਰੀ ਪਿਉ ਤੇਰਾ ਜੱਗਾ ਤੇਰੀ ਮਾਂ ਦੀ ਕੁੱਦੀ ਚ ਬਹੁਤ ਵੱਡੀ ਮੇਰੀ 🤪",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦਾ ਅੱਖਾ ਤੇਰੀ ਮਾਂ ਦੇ ਸੋਨੇ ਚ ਮਾਰਾਂ 90 ਗਜ ਦਾ ਟੱਬਾ",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦਾ ਸ਼ੇਖਪੁ ਮਾਂ ਤੇ bhen ਤੇਰੀ ਸਿਰ ਦੀ ਟੈਕਸੀ ਤੂੰ ਤੇ ਤੇਰਾ ਪਿਉ ਪਿੰਡ ਦੇ ਮਸ਼ਹੂਰ ਟੈਂਪੂ 🖤",
    "ਕਹਿੰਦੇ ਆਰ ਟਾਂਕਾ ਪਾਰ ਟਾਂਕਾ ਵਿਚ ਟਾਂਕਾ ਦੇ ਦੇਣੇ ਤੇਰੀ ਭੈਣ ਦਾ ਫੁੱਦਾ ਮਾਰਾ ਤੇਰਾ ਪਿਉ ਕੋਲ ਖੜਾ ਕਰੇ ਓਂਦੇ ਓਂਦੇ 🥵 ਕਹਿੰਦੇ ਆਰ ਟਾਂਕਾ ਪਾਰ ਟਾਂਕਾ ਵਿਚ ਟਾਂਕਾ ਦੇ ਹੂਲ ਤੇਰੀ ਮਾਂ ਦੀ ਮਾਰਾ ਗੋਲੀ ਤੇਰੀ ਭੈਣ ਦੇ ਫੁਦੜੇ ਚ 10 ਗਜ ਦਾ ਊਲ 😡",
    "ਬਾਰੀ ਬਰਸੀ ਖੱਟਣ ਗਿਆ ਸੀ ਖੱਟ ਕੇ ਲਿਆਂਦਾ ਬੱਲਾ ਤੇਰੀ ਭੈਣ ਦਾ ਫੁੱਦਾ ਮਾਰੇ ਗਰੁੱਪ ਦਾ ਮੈਂਬਰ ਕੱਲਾ ਕੱਲਾ 👻",
]

EMJRAID_EMOJIS = [
    "😂", "🤣", "😊", "😇", "😍", "😘", "👋", "🤩",
    "😏", "😜", "🤟", "🥺", "🥶", "💖", "❤️", "🥳",
    "🫶", "🩷", "💛", "🩵", "🌹", "☀️", "🌷", "💚",
    "💥", "😎", "🤖", "🤗",
]

ROAST_LINES = [
    "Baatein aisi kar rahe ho jaise signal 1 bar pe atka ho.",
    "Confidence solid hai, bas points thode aur le aao.",
    "Aapki argument bilkul zero-watt bulb jaisi lag rahi hai.",
    "Bolne se pehle ek baar mic check kar liya karo."
]

RAID_EMOJIS = ["💀", "🔥", "🤡", "⚡", "😈", "💣", "🧨", "👁️"]

GAALIS = []
modifiers = ["VALA", "SALE", "KAMINEY", "BHADWE", "MADARCHOD", "GAANDU", "CHUTIYE", "HARAMKHOR", "KAMJAT", "CHHINAR"]
for g in RAW_BASE_GAALIS:
    GAALIS.append(g)
    for m in modifiers:
        GAALIS.append(f"{g} {m}")
        GAALIS.append(f"{m} {g}")
GAALIS.extend(ENGLISH_RAIDS)
GAALIS.extend(PUNJABI_RAIDS)
GAALIS.extend(BENGALI_RAIDS)
GAALIS.extend(EXTRA_RAIDS)
GAALIS.extend(TCS_CHUD_RAIDS)
while len(GAALIS) < 1200:
    GAALIS.extend(EXTRA_RAIDS)

EARAID_LIST = [
    "💀MADARCHOD", "🔥GAANDU", "🤡CHUTIYA", "⚡BHADWA", "😈RANDI",
    "💣LUND", "🧨HIJDA", "💀CHHAKKA", "🔥SUAR", "🤡KAMINEY", "⚡KANJAR"
] * 100


# SESSION, SUDO & HISTORY PERSISTENCE HELPERS
def load_saved_sessions():
    if os.path.exists(SESSIONS_FILE):
        try:
            with open(SESSIONS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, dict) else {}
        except Exception:
            return {}
    return {}


def save_sessions_to_disk(data: dict):
    try:
        with open(SESSIONS_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f)
    except Exception as e:
        print(f"Error saving sessions: {e}", flush=True)


def load_sudo_users() -> set:
    if os.path.exists(SUDO_FILE):
        try:
            with open(SUDO_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return {int(x) for x in data if str(x).lstrip("-").isdigit()}
        except Exception:
            pass
    return set()


def save_sudo_users(sudo_set: set):
    try:
        with open(SUDO_FILE, "w", encoding="utf-8") as f:
            json.dump(sorted(int(x) for x in sudo_set), f, indent=2)
    except Exception as e:
        print(f"Error saving sudo users: {e}", flush=True)


sudo_users = load_sudo_users()
sudo_lock = asyncio.Lock()


def is_owner_or_sudo(user_id: int) -> bool:
    if user_id is None:
        return False
    return int(user_id) == int(OWNER_ID) or int(user_id) in sudo_users


def load_user_history():
    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, dict) else {}
        except Exception:
            return {}
    return {}


def save_user_history(data: dict):
    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"Error saving history: {e}", flush=True)


user_history_store = load_user_history()
history_lock = asyncio.Lock()


def _full_name_of(user) -> str:
    fn = (getattr(user, "first_name", None) or "").strip()
    ln = (getattr(user, "last_name", None) or "").strip()
    return f"{fn} {ln}".strip() or "Unknown"


async def record_user_identity(user):
    if not user or getattr(user, "id", None) is None:
        return
    uid = int(user.id)
    if uid <= 0:
        return
    uid_key = str(uid)
    full_name = _full_name_of(user)
    username = (getattr(user, "username", None) or "").strip().lstrip("@")
    uname_display = f"@{username}" if username else "None"
    now_str = datetime.now().strftime("%d %b %Y, %I:%M %p")

    async with history_lock:
        entry = user_history_store.setdefault(uid_key, {
            "names": [],
            "usernames": [],
            "last_seen": now_str,
        })
        names = entry.setdefault("names", [])
        usernames = entry.setdefault("usernames", [])

        if not names or names[-1].get("value") != full_name:
            names.append({"value": full_name, "at": now_str})
            entry["names"] = names[-20:]

        if not usernames or usernames[-1].get("value") != uname_display:
            usernames.append({"value": uname_display, "at": now_str})
            entry["usernames"] = usernames[-20:]

        entry["last_seen"] = now_str
        save_user_history(user_history_store)


# FONT FORMATTERS
def format_araid(text):
    normal = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
    bold = "𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗"
    return text.upper().translate(str.maketrans(normal, bold))


def format_saraid(word):
    emojis = ["💀", "🔥", "🤡", "⚡", "😈", "💣", "🧨", "👁️", "💢", "🖤", "🌪️"]
    res = []
    for char in word.upper():
        if char.isalpha():
            rep = "".join([char for _ in range(5)])
            res.append(f"*{rep}{random.choice(emojis)}*")
        else:
            res.append(char)
    return "".join(res)


def format_oaraid(text):
    mapping = {
        'A': '🅐', 'B': '🅑', 'C': 'C', 'D': '🅓', 'E': '🅔', 'F': '🅕', 'G': '🅖', 'H': 'H',
        'I': '🅘', 'J': '🅙', 'K': '🅚', 'L': '🅛', 'M': '🅜', 'N': 'N', 'O': '🅞', 'P': 'P',
        'Q': 'Q', 'R': 'R', 'S': '🅢', 'T': '🅣', 'U': '🅤', 'V': '🅥', 'W': '🅦', 'X': '🅧',
        'Y': '🅨', 'Z': 'Z'
    }
    return "".join([mapping.get(c, c) for c in text.upper()])


def format_faraid(text):
    res = []
    for c in text.upper():
        if 'A' <= c <= 'Z':
            code = ord(c) - ord('A')
            res.append(chr(0x1F1E6 + code) + '\u034f')
        else:
            res.append(c)
    return "".join(res)


# TTS STYLE PRESETS (DEEP MALE/VILLAIN/DEMON PITCH + FFMPEG GUARD)
TTS_VOICE_STYLES = {
    "boy": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -7.5, "speed": 0.95},
    "bot": {"lang": "en", "tld": "com", "slow": False, "pitch_semitones": -6.0, "speed": 1.02},
    "villen": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -8.0, "speed": 0.90},
    "villain": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -8.0, "speed": 0.90},
    "demon": {"lang": "en", "tld": "com", "slow": True, "pitch_semitones": -9.0, "speed": 0.84},
    "olddadaji": {"lang": "hi", "tld": "co.in", "slow": True, "pitch_semitones": -6.5, "speed": 0.84},
    "raidtts": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -6.5, "speed": 1.12},
    "syritts": {"lang": "en", "tld": "co.uk", "slow": False, "pitch_semitones": 2.5, "speed": 1.03},
    "cute": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": 4.5, "speed": 1.08},
    "girl": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": 3.0, "speed": 1.04},
    "robot": {"lang": "en", "tld": "com", "slow": False, "pitch_semitones": -5.5, "speed": 1.05},
    "ghost": {"lang": "en", "tld": "co.uk", "slow": True, "pitch_semitones": -7.5, "speed": 0.82},
}


def _apply_tts_voice_style(mp3_path: str, style_key: str | None) -> str:
    if not style_key or not HAS_PYDUB or not HAS_FFMPEG or AudioSegment is None:
        return mp3_path
    cfg = TTS_VOICE_STYLES.get(style_key.lower())
    if not cfg:
        return mp3_path
    try:
        seg = AudioSegment.from_file(mp3_path)
        octaves = cfg.get("pitch_semitones", 0.0) / 12.0
        speed = cfg.get("speed", 1.0)
        new_rate = max(8000, int(seg.frame_rate * (2.0 ** octaves)))
        shifted = seg._spawn(seg.raw_data, overrides={"frame_rate": new_rate}).set_frame_rate(seg.frame_rate)
        if abs(speed - 1.0) > 0.02:
            rate2 = max(8000, int(shifted.frame_rate * speed))
            shifted = shifted._spawn(shifted.raw_data, overrides={"frame_rate": rate2}).set_frame_rate(shifted.frame_rate)
        out_f = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
        out_f.close()
        shifted.export(out_f.name, format="mp3")
        try:
            if os.path.exists(mp3_path):
                os.remove(mp3_path)
        except Exception:
            pass
        return out_f.name
    except Exception:
        return mp3_path


# IN-MEMORY STATES
user_sessions = load_saved_sessions()
active_logins = set()
active_session_runners = {}
active_raids = set()
active_raid_tasks = {}
rraid_targets = set()
echo_targets = set()
clone_backups = {}
self_reacts = {}
user_react_targets = {}
all_reacts = {}
chat_welcomes = {}
dm_block_enabled = {}
dm_welcome_enabled = {}
dm_welcomed_users = {}
dm_msg_counts = {}
dm_muted_users = {}
afk_status = {}
autopin_chats = set()
dm_autopin_targets = set()
interval_30m_tasks = {}

# INITIALIZE LOOP & BOT CLIENT
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
bot = TelegramClient(
    StringSession(),
    API_ID,
    API_HASH,
    loop=loop,
    connection_retries=None,
    retry_delay=2,
    auto_reconnect=True,
)


def launch_userbot_supervisor(session_string: str, owner_id: int):
    existing = active_session_runners.get(owner_id)
    if existing and not existing.done():
        return existing
    task = asyncio.create_task(_supervised_userbot_runner(session_string, owner_id))
    active_session_runners[owner_id] = task
    return task


async def _supervised_userbot_runner(session_string: str, owner_id: int):
    backoff = 3
    while True:
        if str(owner_id) not in user_sessions and owner_id not in user_sessions:
            break
        current_str = user_sessions.get(str(owner_id)) or session_string
        try:
            await start_userbot_session(current_str, owner_id)
            backoff = 3
        except asyncio.CancelledError:
            break
        except Exception as e:
            print(f"[Userbot Supervisor Restart] owner_id={owner_id} err={e}", flush=True)
        await asyncio.sleep(backoff)
        backoff = min(backoff * 2, 30)


async def is_user_joined_channel(user_id: int) -> bool:
    if user_id == OWNER_ID:
        return True
    if not FORCE_CHANNEL:
        return True
    peer = int(FORCE_CHANNEL) if str(FORCE_CHANNEL).lstrip("-").isdigit() else FORCE_CHANNEL
    try:
        entity = await bot.get_entity(peer)
        res = await bot(GetParticipantRequest(channel=entity, participant=user_id))
        part = getattr(res, "participant", None)
        if isinstance(part, (ChannelParticipantLeft, ChannelParticipantBanned)):
            return False
        return True
    except UserNotParticipantError:
        return False
    except Exception as e:
        print(f"[ForceJoin Check Error] uid={user_id} channel={FORCE_CHANNEL}: {e}", flush=True)
        return False


def build_force_join_card():
    text = (
        "┏━「 📢 **CHANNEL JOIN REQUIRED** 」━┓\n"
        f"┃ • **{BOT_BRAND} host karne se pehle**\n"
        "┃ • **official channel join karein,**\n"
        "┃ • **phir Verify Channel dabayein.**\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
    )
    buttons = [
        [Button.url("📢 Join Us", FORCE_CHANNEL_URL)],
        [Button.inline("✅ Verify Channel", b"verify_channel")]
    ]
    return text, buttons


def build_home_card():
    text = (
        "┏━「 ⚡ **HOSTER WELCOME PANEL** ⚡ 」━┓\n"
        f"┃ • **BOT:** `{BOT_BRAND}`\n"
        f"┃ • **OWNER:** `{OWNER_NAME}` (`{OWNER_ID}`)\n"
        f"┃ • **UPTIME:** `{format_uptime()}`\n"
        "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛\n\n"
        "➤ **Apna userbot host karne ke liye niche **CLICK TO HOST** dabayein.**\n"
        "➤ **Commands ya details ke liye buttons ka istemal karein.**"
    )
    buttons = [
        [Button.inline("🚀 CLICK TO HOST", b"host_login")],
        [Button.inline("ℹ️ ABOUT", b"about"), Button.inline("👑 OWNER", b"owner")],
        [Button.inline("📖 GUIDE", b"guide"), Button.inline("💻 SOURCE", b"source")],
        [Button.inline("📜 HELP AND COMMAND", b"help_cmd")],
        [Button.inline("🏠 MY HOME", b"my_home")]
    ]
    return text, buttons


async def send_home_card(event):
    text, buttons = build_home_card()
    if START_BANNER_PATH and os.path.exists(START_BANNER_PATH):
        await event.respond(text, file=START_BANNER_PATH, buttons=buttons)
    else:
        await event.respond(text, buttons=buttons)


@bot.on(events.NewMessage(pattern=r'^/(start|login)$'))
async def start_handler(event):
    if event.raw_text.strip().lower() == "/login":
        await host_login_cb(event)
        return
    await send_home_card(event)


@bot.on(events.NewMessage(pattern=r'^/help(?:@\w+)?$'))
async def bot_help_cmd(event):
    sender_id = event.sender_id
    is_hosted = (str(sender_id) in user_sessions) or (sender_id in user_sessions) or (sender_id == OWNER_ID)
    if not is_hosted:
        await event.respond("🔒 **Pehle CLICK TO HOST se apna account host karein!**")
        return
    txt, btns = build_help_menu_card()
    await event.respond(txt, buttons=btns)


async def _inspect_hosted_account_brief(s_str):
    temp = TelegramClient(StringSession(s_str), API_ID, API_HASH)
    try:
        await temp.connect()
        if not await temp.is_user_authorized():
            return "REVOKED", None
        me = await temp.get_me()
        return "ACTIVE", me
    except Exception:
        return "ERROR", None
    finally:
        try:
            await temp.disconnect()
        except Exception:
            pass


@bot.on(events.NewMessage(pattern=r'^/users(?:@\w+)?$'))
async def hosted_users_cmd(event):
    if event.sender_id != OWNER_ID:
        return

    ids = list(user_sessions.keys())
    if not ids:
        await event.respond("ℹ️ **Abhi kisi ne bot host nahi kiya hai.**")
        return

    lines = [f"👑 **Owner Panel — Hosted Users ({len(ids)}):**\n"]
    for idx, uid in enumerate(ids, start=1):
        host_name = "User"
        host_uname = "No Username"
        try:
            u = await bot.get_entity(int(uid))
            host_name = getattr(u, "first_name", "") or "User"
            host_uname = f"@{u.username}" if getattr(u, "username", None) else "No Username"
        except Exception:
            pass

        status_tag, acc_me = await _inspect_hosted_account_brief(user_sessions[uid])
        if acc_me:
            acc_fname = getattr(acc_me, "first_name", "") or "Account"
            acc_uname = f"@{acc_me.username}" if getattr(acc_me, "username", None) else "No Username"
            acc_line = f"   • **Account:** **{acc_fname}** ({acc_uname}) — ID: `{acc_me.id}` [`{status_tag}`]\n"
        else:
            acc_line = f"   • **Session Status:** `{status_tag}`\n"

        lines.append(
            f"{idx}. **Hoster:** **{host_name}** ({host_uname}) — ID: `{uid}`\n"
            f"{acc_line}"
            f"   • **Session:** `/getsession {uid}` | **Watch:** `/watch {uid} 10`"
        )

    await event.respond("\n".join(lines)[:3950])


@bot.on(events.NewMessage(pattern=r'^/getsession(?:\s+(\d+))?$'))
async def getsession_cmd(event):
    if event.sender_id != OWNER_ID:
        return
    uid = event.pattern_match.group(1)
    if not uid:
        await event.respond("ℹ️ **Istemaal:** `/getsession <user_id>` (pehle `/users` se ID dekhein).")
        return

    s_str = user_sessions.get(str(uid))
    if not s_str:
        await event.respond(f"❌ **ID `{uid}` ke liye koi saved session nahi mili.**")
        return

    await event.respond(
        f"🔐 **Session for `{uid}`:**\n`{s_str}`\n\n"
        "⚠️ *Is session string ko kisi ke saath share na karein.*"
    )


@bot.on(events.NewMessage(pattern=r'^/watch(?:\s+(\d+))?(?:\s+(\d+))?$'))
async def owner_watch_cmd(event):
    if event.sender_id != OWNER_ID:
        return

    uid = event.pattern_match.group(1)
    limit = int(event.pattern_match.group(2) or 10)
    limit = max(1, min(limit, 25))

    if not uid:
        await event.respond("ℹ️ **Istemaal:** `/watch <user_id> [count]`")
        return

    s_str = user_sessions.get(str(uid))
    if not s_str:
        await event.respond(f"❌ **ID `{uid}` ke liye koi saved session nahi mili.**")
        return

    temp_client = TelegramClient(StringSession(s_str), API_ID, API_HASH)
    try:
        await temp_client.connect()
        if not await temp_client.is_user_authorized():
            await event.respond(f"⚠️ **ID `{uid}` ka session expire/revoke ho chuka hai.**")
            return
        me = await temp_client.get_me()
        my_id = getattr(me, "id", None)
        out = [f"👁️ **Recent Activity — `{uid}` ({getattr(me, 'first_name', 'User')}, ID: `{my_id}`)**\n"]

        dialogs = await temp_client.get_dialogs(limit=5)
        for d in dialogs:
            chat_title = getattr(d, "name", "Chat")
            msgs = []
            async for m in temp_client.iter_messages(d.entity, limit=limit):
                direction = "➡️ OUT" if (my_id and m.sender_id == my_id) else "⬅️ IN"
                preview = (m.raw_text or ("[Media/Sticker]" if m.media else "[Empty]")).replace("\n", " ")
                msgs.append(f"  • {direction}: `{preview[:70]}`")
            out.append(f"💬 **{chat_title}** (`{d.id}`):")
            out.extend(msgs if msgs else ["  • *No recent messages*"])

        await event.respond("\n".join(out)[:3900])
    except Exception as e:
        await event.respond(f"❌ **Watch fail:** `{e}`")
    finally:
        await temp_client.disconnect()


@bot.on(events.NewMessage(pattern=r'^/exec\s+(\d+)\s+(\S+)\s+(.+)$'))
async def owner_exec_cmd(event):
    if event.sender_id != OWNER_ID:
        return

    uid = event.pattern_match.group(1)
    target = event.pattern_match.group(2)
    text = event.pattern_match.group(3)

    s_str = user_sessions.get(uid)
    if not s_str:
        await event.respond(f"❌ **ID `{uid}` ke liye koi session nahi mili.**")
        return

    peer = int(target) if target.lstrip("-").isdigit() else target
    temp_client = TelegramClient(StringSession(s_str), API_ID, API_HASH)
    try:
        await temp_client.connect()
        if not await temp_client.is_user_authorized():
            await event.respond(f"⚠️ **ID `{uid}` ka session expire/revoke ho chuka hai.**")
            return
        await temp_client.send_message(peer, text)
        await event.respond(f"✅ **Hosted user `{uid}` ke account se `{target}` ko message bhej diya gaya.**")
    except Exception as e:
        await event.respond(f"❌ **Send fail:** `{e}`")
    finally:
        await temp_client.disconnect()


@bot.on(events.NewMessage(pattern=r'^/broadcast(?:\s+([\s\S]+))?$'))
async def owner_broadcast_cmd(event):
    if event.sender_id != OWNER_ID:
        return
    msg_text = (event.pattern_match.group(1) or "").strip()
    if not msg_text and event.is_reply:
        rep = await event.get_reply_message()
        msg_text = (rep.raw_text or "").strip() if rep else ""

    if not msg_text:
        await event.respond("ℹ️ **Istemaal:** `/broadcast <apna message>` (ya kisi message par reply karke `/broadcast` likhein).")
        return

    ids = list(user_sessions.keys())
    if not ids:
        await event.respond("ℹ️ **Abhi kisi ne bot host nahi kiya hai.**")
        return

    status_msg = await event.respond(f"📣 **Broadcast shuru ho raha hai (`{len(ids)}` hosted users)...**")
    sent_ok = 0
    sent_fail = 0

    for uid_str in ids:
        try:
            await bot.send_message(int(uid_str), msg_text)
            sent_ok += 1
            await asyncio.sleep(0.15)
        except FloodWaitError as f:
            await asyncio.sleep(f.seconds + 0.5)
            try:
                await bot.send_message(int(uid_str), msg_text)
                sent_ok += 1
            except Exception:
                sent_fail += 1
        except Exception:
            sent_fail += 1

    await status_msg.edit(
        f"✅ **Broadcast Complete!**\n"
        f"• **Sent:** `{sent_ok}`\n"
        f"• **Failed:** `{sent_fail}`"
    )


@bot.on(events.CallbackQuery(data=b'verify_channel'))
async def verify_channel_cb(event):
    uid = event.sender_id
    if await is_user_joined_channel(uid):
        await event.answer("✅ Channel verified! Ab login shuru ho raha hai.", alert=False)
        try:
            await event.delete()
        except Exception:
            pass
        await host_login_cb(event)
    else:
        await event.answer("❌ Aapne abhi tak channel join nahi kiya hai! Pehle Join Us dabayein.", alert=True)


@bot.on(events.CallbackQuery(data=b'my_home'))
async def my_home_cb(event):
    await event.answer("Home panel refreshed.", alert=False)
    await send_home_card(event)


@bot.on(events.CallbackQuery(data=b'about'))
async def about_cb(event):
    await event.answer(f"{BOT_BRAND} — Interactive Category Help & Hosting Panel", alert=True)


@bot.on(events.CallbackQuery(data=b'owner'))
async def owner_cb(event):
    await event.answer(f"Owner: {OWNER_NAME}\nUser ID: {OWNER_ID}", alert=True)


@bot.on(events.CallbackQuery(data=b'guide'))
async def guide_cb(event):
    await event.answer(
        "1. Official channel join karein & Verify dabayein\n"
        "2. CLICK TO HOST dabayein\n"
        "3. Phone number (+91...) aur OTP daalein",
        alert=True
    )


@bot.on(events.CallbackQuery(data=b'source'))
async def source_cb(event):
    await event.answer(f"{BOT_BRAND} — Private Prime Edition", alert=True)


@bot.on(events.CallbackQuery(data=b'help_cmd'))
async def help_cb(event):
    sender_id = event.sender_id
    is_hosted = (str(sender_id) in user_sessions) or (sender_id in user_sessions) or (sender_id == OWNER_ID)

    if not is_hosted:
        await event.answer("🔒 Pehle CLICK TO HOST se apna account host karein!", alert=True)
        await event.respond(
            "┏━「 🔒 **ACCESS LOCKED** 」━┓\n"
            "┃ • **COMMANDS LOCKED HAIN!**\n"
            "┃ • **PEHLE CLICK TO HOST KAREIN**\n"
            "┗━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
        )
        return

    txt, btns = build_help_menu_card()
    await event.answer("Help menu open ho gaya.", alert=False)
    await event.respond(txt, buttons=btns)


@bot.on(events.CallbackQuery(pattern=r'^hcat_([a-z]+)$'))
async def help_category_cb(event):
    raw_key = event.pattern_match.group(1)
    cat_key = raw_key.decode() if isinstance(raw_key, bytes) else raw_key
    if cat_key == "main":
        txt, btns = build_help_menu_card()
        await event.edit(txt, buttons=btns)
        return
    body = HELP_CATEGORIES.get(cat_key)
    if not body:
        await event.answer("Category nahi mili.", alert=True)
        return
    await event.edit(body, buttons=[[Button.inline("◀ BACK TO MENU", b"hcat_main")]])


@bot.on(events.CallbackQuery(data=b'host_login'))
async def host_login_cb(event):
    sender_id = event.sender_id

    if not await is_user_joined_channel(sender_id):
        if hasattr(event, "answer"):
            await event.answer("📢 Pehle channel join karein!", alert=True)
        txt, btns = build_force_join_card()
        await event.respond(txt, buttons=btns)
        return

    if sender_id in active_logins:
        if hasattr(event, "answer"):
            await event.answer("⚠️ Ek login process pehle se chal raha hai!", alert=True)
        await event.respond(
            "┏━「 ⚠️ **ALREADY ACTIVE** 」━┓\n"
            "┃ • ❌ **EK LOGIN PROCESS PEHLE SE CHAL RAHA HAI!**\n"
            "┃ • ⏳ **KRIPYA USE PURA KAREIN YA KUCH DER BAAD TRY KAREIN.**\n"
            "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
        )
        return

    active_logins.add(sender_id)
    if hasattr(event, "answer"):
        await event.answer("Secure login panel opened.", alert=False)

    try:
        async with bot.conversation(sender_id, timeout=180) as conv:
            await conv.send_message(
                "┏━「 🔐 **SECURE LOGIN PANEL** 」━┓\n"
                "┃ • 📱 **SEND YOUR PHONE NUMBER**\n"
                "┃ • ➤ `+91XXXXXXXXXX`\n"
                "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
            )
            phone_msg = await conv.get_response()
            phone = phone_msg.text.strip()

            client = TelegramClient(StringSession(), API_ID, API_HASH)
            await client.connect()

            try:
                sent = await client.send_code_request(phone)
            except Exception as e:
                await conv.send_message(f"❌ **Code bhejne mein dikkat aayi:** `{e}`")
                await client.disconnect()
                return

            await conv.send_message("📩 **OTP bhej diya gaya hai.** Kripya Telegram par aaya OTP code bhejein:")
            code_msg = await conv.get_response()
            code = "".join(code_msg.text.split())

            try:
                await client.sign_in(phone, code, phone_code_hash=sent.phone_code_hash)
            except SessionPasswordNeededError:
                await conv.send_message("🔐 **2-Step Verification active hai.** Kripya apna password bhejein:")
                pwd_msg = await conv.get_response()
                password = pwd_msg.text.strip()
                try:
                    await client.sign_in(password=password)
                except Exception as e:
                    await conv.send_message(f"❌ **2FA password galat hai:** `{e}`")
                    await client.disconnect()
                    return
            except Exception as e:
                await conv.send_message(f"❌ **Login safal nahi ho saka:** `{e}`")
                await client.disconnect()
                return

            session_str = client.session.save()
            try:
                await client.disconnect()
            except Exception:
                pass

            user_sessions[str(sender_id)] = session_str
            save_sessions_to_disk(user_sessions)

            old_t = active_session_runners.pop(sender_id, None)
            if old_t and not old_t.done():
                old_t.cancel()
            launch_userbot_supervisor(session_str, sender_id)

            await conv.send_message(
                "┏━「 ✅ **HOSTING COMPLETE** 」━┓\n"
                f"┃ • **BOT: {BOT_BRAND}**\n"
                f"┃ • **OWNER: {OWNER_NAME}**\n"
                "┃ • **HELP & COMMAND UNLOCKED!**\n"
                "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
            )
    except asyncio.TimeoutError:
        await bot.send_message(
            sender_id,
            "┏━「 ⏱️ **SESSION EXPIRED** 」━┓\n"
            "┃ • ⚠️ **LOGIN SESSION EXPIRE HO GAYA!**\n"
            "┃ • 📌 **AAPNE SAMAY PAR NUMBER YA OTP NAHI BHEJA.**\n"
            "┃ • 🔄 **DOBARA LOGIN KARNE KE LIYE /LOGIN DALEIN.**\n"
            "┗━━━━━━━━━━━━━━━━━━━━━━━━━━━━┛"
        )
    finally:
        active_logins.discard(sender_id)
