import os
import sys
import json
import time
import asyncio
import random
import re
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


def run_web():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), H).serve_forever()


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
        "• `.autopin on <id>` • `.autopin off <id>`\n"
        "• `.dmautopin on <t>` • `.dmautopin off <t>`\n"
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
    "TERI BEHEN KI CHUT MEIN SAHARA DESERRT YE BBAAP KI RET",
    "YE BAAP KI DDUKAAN TERI MAA KE BHOSDE PE LOUIS VUITTTON0",
    "TERI BEHEN KI CHUT ME1N NOR7H POLE YE BAAP KI THAND2",
    "YE BAAP KA HEADQUARTERS TE2I MAA KI CHUT PE MICROSOFT",
    "TERI BEH3N KE BHOSDE MEIN GREAT BARRIER REEF YE BAAP KA SSAMUNDAR8",
    "YE BAAP KI VALUE TERI MAA KKI CHUT 9OLD SE BHI JYADA1",
    "TERI BEHEN KI CHUT MEIN EVEEEREST MOUNTAIN YE BAAP KI UNCHAI6",
    "YE BAAP KA STORE TERI MMAA KE BH0SDE PE APPLE7",
    "TERI BEHE2 KI CHUT MEIN GRAND PRIX RACE YYE BAAP KI SPEED4",
    "YE BAAP KI CAFE TE2I MAA KI CHUT PPE STARBUCKS4",
    "YE BAAP TERI MAA KI CHUT MEI2 ROCKET LAUNCH KA2KE SPACE BHEJ DETA HAI",
    "TERI BEHEN KKE BHOSDE MEIN YE BAAP DISCO LIGHT LAGA KE PA2TY KARTA HAI",
    "YE BAAAP TERI MAA KI CHUT PE SCHOOL KHOL KEE SABKO PADHATA HAI",
    "TERI BEEHEN KI CHUT MEIN YE BAAP SWIMMING POOL BANA KE 7AIRTA HAI",
    "YE BAAP TERI MAA KE BHOSDE MEI2 GOLD MINE S3 SONA NIKALTA HAI",
    "TERI BEHEN KI CHUT PE YE BAAAP CINEMA HALL BANA KE MOVIE DIKHA4TA HAI5",
    "YE BAAP TTERI MAA KI CHUT MEIN FACTORY LAGA KE PRODUCTIO2 SHURU KARTA HAI",
    "TERI BEHEN KE BHOSDE M3IN YE BAAP GARDEN BANA K3 PHOOL LAGATA HAI9",
    "YE BAAP TERI MAA KI CHUTT PE MALL B4NA KE SHOPPING KARTA HAI4",
    "TERI BBEHEN KI CHUT MEIN YE BAAP HOTEL KHOL KE BUSIN3SS CHALATA HAI",
    "YE BAAP TERI MAA KE BHOSDE MEIN T3MPLE B4NA KE POOJA KARTA HAI3",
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

# #TCS RAID LINES FOR .tcschud (INCLUDES ALL 10 NEW SCREENSHOTS WITH #TCS PREFIX)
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

# .tmkcchud RAID LINES (PRESERVED + ALL NEW SCREENSHOTS WITHOUT #TCS + tmkc_lines.txt SUPPORT)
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


# 15-15 UNIQUE LINES FOR GOOD MORNING, GOOD NIGHT & SHAYARI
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

# ONE-WORD & TUKDA HEAVY GAALI DATABASE (.oneraid ke liye tukda lines)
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

# Expanding dynamically to 1000+ heavy raid variants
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


# TTS STYLE PRESETS
TTS_VOICE_STYLES = {
    "boy": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -1.5, "speed": 1.02},
    "bot": {"lang": "en", "tld": "com", "slow": False, "pitch_semitones": -2.5, "speed": 1.05},
    "villen": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -4.0, "speed": 0.94},
    "villain": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": -4.0, "speed": 0.94},
    "demon": {"lang": "en", "tld": "com", "slow": True, "pitch_semitones": -5.5, "speed": 0.86},
    "olddadaji": {"lang": "hi", "tld": "co.in", "slow": True, "pitch_semitones": -3.0, "speed": 0.85},
    "raidtts": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": 1.5, "speed": 1.18},
    "syritts": {"lang": "en", "tld": "co.uk", "slow": False, "pitch_semitones": 2.0, "speed": 1.03},
    "cute": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": 3.5, "speed": 1.08},
    "girl": {"lang": "hi", "tld": "co.in", "slow": False, "pitch_semitones": 3.0, "speed": 1.04},
    "robot": {"lang": "en", "tld": "com", "slow": False, "pitch_semitones": -3.5, "speed": 1.12},
    "ghost": {"lang": "en", "tld": "co.uk", "slow": True, "pitch_semitones": -6.0, "speed": 0.82},
}


def _apply_tts_voice_style(mp3_path: str, style_key: str | None) -> str:
    if not style_key or not HAS_PYDUB or AudioSegment is None:
        return mp3_path
    cfg = TTS_VOICE_STYLES.get(style_key.lower())
    if not cfg:
        return mp3_path
    try:
        seg = AudioSegment.from_file(mp3_path)
        octaves = cfg.get("pitch_semitones", 0.0) / 12.0
        speed = cfg.get("speed", 1.0)
        new_rate = int(seg.frame_rate * (2.0 ** octaves))
        shifted = seg._spawn(seg.raw_data, overrides={"frame_rate": new_rate}).set_frame_rate(seg.frame_rate)
        if abs(speed - 1.0) > 0.02:
            rate2 = int(shifted.frame_rate * speed)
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
active_session_runners = {}  # owner_id: asyncio.Task
active_raids = set()         # (owner_id, chat_id)
active_raid_tasks = {}       # (owner_id, chat_id): asyncio.Task
rraid_targets = set()        # (owner_id, chat_id, user_id)
echo_targets = set()         # (owner_id, chat_id, user_id)
clone_backups = {}           # owner_id: dict
self_reacts = {}             # (owner_id, chat_id): emoji
user_react_targets = {}      # (owner_id, chat_id): set of user_ids
all_reacts = {}              # (owner_id, chat_id): [emojis]
chat_welcomes = {}           # (owner_id, chat_id): {'text': str, 'media': file}
dm_block_enabled = {}        # owner_id: bool
dm_welcome_enabled = {}      # owner_id: bool
dm_welcomed_users = {}       # owner_id: set of user_ids
dm_msg_counts = {}           # owner_id: {sender_id: int}
dm_muted_users = {}          # owner_id: set of user_ids
afk_status = {}              # owner_id: str (reason)
autopin_chats = set()        # (owner_id, chat_id)
dm_autopin_targets = set()   # (owner_id, user_id)
interval_30m_tasks = {}      # (owner_id, chat_id): asyncio.Task

# INITIALIZE LOOP & BOT CLIENT (LOCK-FREE STRINGSESSION + AUTO RECONNECT)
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
    """Ek hi owner ke liye duplicate supervisor nahi chalne deta aur crash/disconnect par auto-restart karta hai."""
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


# DYNAMIC USERBOT SESSION RUNNER (DIRECT FUN/TTS IN CHAT + STEALTH SAVED LOGS + WATCHDOG)
async def start_userbot_session(session_string, owner_id):
    ubot = TelegramClient(
        StringSession(session_string),
        API_ID,
        API_HASH,
        connection_retries=None,
        retry_delay=2,
        auto_reconnect=True,
    )
    dm_muted_users.setdefault(owner_id, set())
    dm_welcome_enabled.setdefault(owner_id, True)
    dm_welcomed_users.setdefault(owner_id, set())
    dm_msg_counts.setdefault(owner_id, {})
    timebio_tasks = {}
    chup_muted_users = set()

    def _rkey(chat_id):
        return (owner_id, chat_id)

    async def _stealth_delete(event):
        """DM ya GC mein chalayi gayi command ka message turant delete karta hai."""
        try:
            await event.delete()
        except Exception:
            pass

    async def _saved_report(event, text):
        """Admin/system/raid status/logs ko Saved Messages ('me') mein monospace box mein bhejta hai."""
        clean_txt = str(text).replace("```", "").strip()
        scope_label = f"DM (`{event.chat_id}`)" if event.is_private else f"GC (`{event.chat_id}`)"
        formatted = f"🛡️ **{scope_label}:**\n```{clean_txt}```"
        try:
            await ubot.send_message("me", formatted[:3950])
        except Exception:
            pass

    async def _smart_reply(event, text, delete_cmd=True):
        """Admin/raid/control/status ke liye command delete karke Saved Messages mein report bhejta hai."""
        if delete_cmd:
            await _stealth_delete(event)
        await _saved_report(event, text)

    async def _chat_speak(event, text, reply_to_id=None):
        """Fun, social, text-transform, time/date aur TTS commands ke liye usi DM ya GC mein seedha bolta hai."""
        await _stealth_delete(event)
        try:
            if reply_to_id:
                await ubot.send_message(event.chat_id, text, reply_to=reply_to_id)
            else:
                await ubot.send_message(event.chat_id, text)
        except FloodWaitError as f:
            await asyncio.sleep(f.seconds + 0.5)
            try:
                await ubot.send_message(event.chat_id, text)
            except Exception:
                pass
        except Exception:
            pass

    # GLOBAL OUTGOING COMMAND STEALTH CLEANER (SABSE PEHLE CHALEGA)
    @ubot.on(events.NewMessage(outgoing=True))
    async def global_stealth_command_cleaner(event):
        raw = (event.raw_text or "").strip()
        if owner_id in afk_status and not raw.startswith(".afk"):
            afk_status.pop(owner_id, None)

        if raw.startswith(".") or raw.lower().startswith("/welcome"):
            await _stealth_delete(event)
            return

        r_key = _rkey(event.chat_id)
        if r_key in self_reacts:
            await send_tg_reaction(event.chat_id, event.id, self_reacts[r_key])

    async def send_tg_reaction(target_chat, msg_id, emoji):
        try:
            await ubot(SendReactionRequest(
                peer=target_chat,
                msg_id=msg_id,
                reaction=[ReactionEmoji(emoticon=emoji)]
            ))
            return True
        except Exception:
            try:
                await ubot(SendReactionRequest(
                    peer=target_chat,
                    msg_id=msg_id,
                    reaction=[ReactionEmoji(emoticon=emoji)],
                    big=True
                ))
                return True
            except Exception:
                return False

    async def _extract_reply_target(event):
        if not event.is_reply:
            return None, None
        rep = await event.get_reply_message()
        if not rep:
            return None, None
        sender = await rep.get_sender()
        if sender and getattr(sender, "id", None):
            await record_user_identity(sender)
            t_name = (getattr(sender, "first_name", None) or getattr(sender, "username", None) or "User").strip()
            return rep.id, f"[{t_name}](tg://user?id={sender.id})"
        return rep.id, None

    def _with_tag(text, mention_tag):
        return f"{mention_tag} {text}".strip() if mention_tag else text

    async def _target_entity_from_event(event):
        if event.is_reply:
            rep = await event.get_reply_message()
            if rep and rep.sender_id:
                try:
                    return await ubot.get_entity(rep.sender_id)
                except Exception:
                    return rep.sender_id
        parts = event.raw_text.split(maxsplit=1)
        if len(parts) > 1 and parts[1].strip():
            arg = parts[1].strip().split()[0]
            try:
                peer = int(arg) if arg.lstrip("-").isdigit() else arg
                return await ubot.get_entity(peer)
            except Exception:
                return None
        return None

    # OWNER-ONLY SUDO MANAGEMENT (.addsudo, .rmsudo, .sudolist)
    @ubot.on(events.NewMessage(pattern=r'^\.addsudo\b', outgoing=True))
    async def addsudo_cmd(event):
        if event.sender_id != OWNER_ID:
            await _smart_reply(event, "⛔ Sirf Owner hi sudo add kar sakta hai.")
            return
        target = await _target_entity_from_event(event)
        target_id = getattr(target, "id", None) if target is not None and not isinstance(target, int) else target
        if not target_id:
            await _smart_reply(event, "ℹ️ Istemaal: Reply karein ya .addsudo @username/id likhein.")
            return
        async with sudo_lock:
            sudo_users.add(int(target_id))
            save_sudo_users(sudo_users)
        await _smart_reply(event, f"👑 User {target_id} ko Sudo list mein add kar diya gaya hai.")

    @ubot.on(events.NewMessage(pattern=r'^\.rmsudo\b', outgoing=True))
    async def rmsudo_cmd(event):
        if event.sender_id != OWNER_ID:
            await _smart_reply(event, "⛔ Sirf Owner hi sudo remove kar sakta hai.")
            return
        target = await _target_entity_from_event(event)
        target_id = getattr(target, "id", None) if target is not None and not isinstance(target, int) else target
        if not target_id:
            await _smart_reply(event, "ℹ️ Istemaal: Reply karein ya .rmsudo @username/id likhein.")
            return
        async with sudo_lock:
            sudo_users.discard(int(target_id))
            save_sudo_users(sudo_users)
        await _smart_reply(event, f"🗑️ User {target_id} ko Sudo list se hata diya gaya hai.")

    @ubot.on(events.NewMessage(pattern=r'^\.sudolist$', outgoing=True))
    async def sudolist_cmd(event):
        if not is_owner_or_sudo(event.sender_id):
            return
        if not sudo_users:
            await _smart_reply(event, "ℹ️ Abhi koi Sudo user set nahi hai.")
            return
        items = "\n".join(f"• {uid}" for uid in sorted(sudo_users))
        await _smart_reply(event, f"🛡️ Sudo Users ({len(sudo_users)}):\n{items}")

    # BACKGROUND NAME & USERNAME WATCHER
    @ubot.on(events.UserUpdate)
    async def user_update_history_watcher(event):
        try:
            user = getattr(event, "user", None)
            if user:
                await record_user_identity(user)
        except Exception:
            pass

    @ubot.on(events.NewMessage)
    async def message_identity_history_watcher(event):
        try:
            sender = await event.get_sender()
            if sender:
                await record_user_identity(sender)
        except Exception:
            pass

    # WELCOME FEATURE: SET WELCOME WITH PIC & TEXT
    @ubot.on(events.NewMessage(outgoing=True, pattern=r'^\/welcome'))
    async def set_welcome_handler(event):
        w_key = _rkey(event.chat_id)
        text_arg = event.raw_text.replace('/welcome', '').strip()

        if event.is_reply:
            reply = await event.get_reply_message()
            text = text_arg or (reply.text if reply and reply.text else "Swagat hai! 👋")
            if reply and reply.media:
                chat_welcomes[w_key] = {'text': text, 'media': reply.media}
                await _smart_reply(event, "✅ Welcome photo aur message set ho gaya hai.")
            else:
                chat_welcomes[w_key] = {'text': text, 'media': None}
                await _smart_reply(event, "✅ Welcome message set ho gaya hai.")
        elif event.media:
            text = text_arg or "Swagat hai! 👋"
            chat_welcomes[w_key] = {'text': text, 'media': event.media}
            await _smart_reply(event, "✅ Welcome photo aur message set ho gaya hai.")
        else:
            await _smart_reply(event, "ℹ️ Istemaal: Photo ke saath /welcome [text] bhejein ya photo par reply karein.")

    # WELCOME TRIGGER ON NEW MEMBER
    @ubot.on(events.ChatAction)
    async def welcome_new_member(event):
        if event.user_joined or event.user_added:
            w_key = _rkey(event.chat_id)
            if w_key in chat_welcomes:
                w_data = chat_welcomes[w_key]
                try:
                    if w_data['media']:
                        await ubot.send_file(event.chat_id, w_data['media'], caption=w_data['text'])
                    else:
                        await ubot.send_message(event.chat_id, w_data['text'])
                except Exception:
                    pass

    # 1. AUTO-REACT (A): Self Messages Auto-React
    @ubot.on(events.NewMessage(pattern=r'^\.ar\b', outgoing=True))
    async def ar_command(event):
        args = event.raw_text.split(maxsplit=1)
        r_key = _rkey(event.chat_id)
        if len(args) < 2 or not args[1].strip():
            await _smart_reply(event, "ℹ️ Istemaal: .ar 🔥")
            return
        emoji = args[1].strip().split()[0]
        self_reacts[r_key] = emoji
        await _smart_reply(event, f"✅ Self Auto-React chalu: {emoji}")

    @ubot.on(events.NewMessage(pattern=r'^\.dar$', outgoing=True))
    async def dar_command(event):
        r_key = _rkey(event.chat_id)
        if r_key in self_reacts:
            del self_reacts[r_key]
            await _smart_reply(event, "🛑 Self Auto-React band kar diya gaya hai.")
        else:
            await _smart_reply(event, "ℹ️ Yahan Self Auto-React chalu nahi hai.")

    # 2. AUTO-REACT (B): Target User Auto-React with '🔥'
    @ubot.on(events.NewMessage(incoming=True))
    async def uar_incoming_handler(event):
        r_key = _rkey(event.chat_id)
        sender_id = event.sender_id
        if r_key in user_react_targets and sender_id in user_react_targets[r_key]:
            await send_tg_reaction(event.chat_id, event.id, "🔥")

    @ubot.on(events.NewMessage(pattern=r'^\.uar\b', outgoing=True))
    async def uar_command(event):
        r_key = _rkey(event.chat_id)
        args = event.raw_text.split()
        target_user = None

        if event.is_reply:
            reply_msg = await event.get_reply_message()
            target_user = reply_msg.sender_id
        elif len(args) > 1:
            username = args[1]
            try:
                user_entity = await ubot.get_entity(username)
                target_user = user_entity.id
            except Exception:
                await _smart_reply(event, "❌ User ya username sahi nahi hai.")
                return

        if target_user:
            if r_key not in user_react_targets:
                user_react_targets[r_key] = set()
            user_react_targets[r_key].add(target_user)
            await _smart_reply(event, f"✅ Target User Auto-React (🔥) chalu: {target_user}")
        else:
            await _smart_reply(event, "ℹ️ Istemaal: Kisi message par reply karein ya .uar @username likhein.")

    @ubot.on(events.NewMessage(pattern=r'^\.duar$', outgoing=True))
    async def duar_command(event):
        r_key = _rkey(event.chat_id)
        if r_key in user_react_targets:
            del user_react_targets[r_key]
            await _smart_reply(event, "🛑 User Auto-React band kar diya gaya hai.")
        else:
            await _smart_reply(event, "ℹ️ Is chat mein koi User Auto-React chalu nahi hai.")

    # 3. AUTO-REACT (C): All Messages Auto-React with selected reactions
    @ubot.on(events.NewMessage(incoming=True))
    async def rar_incoming_handler(event):
        r_key = _rkey(event.chat_id)
        if r_key in all_reacts and all_reacts[r_key]:
            emoji = random.choice(all_reacts[r_key])
            await send_tg_reaction(event.chat_id, event.id, emoji)

    @ubot.on(events.NewMessage(pattern=r'^\.rar\b', outgoing=True))
    async def rar_command(event):
        args = event.raw_text.split()
        r_key = _rkey(event.chat_id)
        emojis = [e.strip() for e in args[1:] if e.strip()]
        if not emojis:
            await _smart_reply(event, "ℹ️ Istemaal: .rar 🔥 💀 ⚡")
            return
        all_reacts[r_key] = emojis
        await _smart_reply(event, f"✅ All-Message Auto-React chalu: {' '.join(emojis)}")

    @ubot.on(events.NewMessage(pattern=r'^\.drar$', outgoing=True))
    async def drar_command(event):
        r_key = _rkey(event.chat_id)
        if r_key in all_reacts:
            del all_reacts[r_key]
            await _smart_reply(event, "🛑 All-Message Auto-React band kar diya gaya hai.")
        else:
            await _smart_reply(event, "ℹ️ Is chat mein All-Message Auto-React chalu nahi hai.")

    # 4. REPLY RAID (.rraid / .drraid) & MIRROR ECHO (.echo / .decho)
    @ubot.on(events.NewMessage(pattern=r'^\.rraid$', outgoing=True))
    async def rraid_start_cmd(event):
        if not event.is_reply:
            await _smart_reply(event, "ℹ️ Kisi message par reply karke .rraid likhein.")
            return
        reply = await event.get_reply_message()
        if not reply.sender_id:
            await _smart_reply(event, "❌ Target user ID nahi mil saki.")
            return
        rraid_targets.add((owner_id, event.chat_id, reply.sender_id))
        await _smart_reply(event, f"✅ RRAID chalu ({reply.sender_id}).")

    @ubot.on(events.NewMessage(pattern=r'^\.drraid$', outgoing=True))
    async def rraid_stop_cmd(event):
        if event.is_reply:
            reply = await event.get_reply_message()
            rraid_targets.discard((owner_id, event.chat_id, reply.sender_id))
            await _smart_reply(event, f"🛑 RRAID band ({reply.sender_id}).")
        else:
            for item in [x for x in rraid_targets if x[0] == owner_id and x[1] == event.chat_id]:
                rraid_targets.discard(item)
            await _smart_reply(event, "🛑 Is chat ke saare RRAID band kar diye gaye hain.")

    @ubot.on(events.NewMessage(incoming=True))
    async def rraid_watcher(event):
        if event.sender_id and (owner_id, event.chat_id, event.sender_id) in rraid_targets:
            try:
                sender = await event.get_sender()
                tag = f"[{getattr(sender, 'first_name', None) or 'User'}](tg://user?id={event.sender_id}) " if sender else ""
                await event.reply(f"{tag}{random.choice(GAALIS)}".strip())
            except FloodWaitError as f:
                await asyncio.sleep(f.seconds + 0.5)
            except Exception:
                pass

    @ubot.on(events.NewMessage(pattern=r'^\.echo$', outgoing=True))
    async def echo_start_cmd(event):
        if not event.is_reply:
            await _smart_reply(event, "ℹ️ Kisi message par reply karke .echo likhein.")
            return
        reply = await event.get_reply_message()
        if not reply.sender_id:
            await _smart_reply(event, "❌ Target user ID nahi mil saki.")
            return
        echo_targets.add((owner_id, event.chat_id, reply.sender_id))
        await _smart_reply(event, f"🔁 Mirror Echo chalu ({reply.sender_id}).")

    @ubot.on(events.NewMessage(pattern=r'^\.decho$', outgoing=True))
    async def echo_stop_cmd(event):
        if event.is_reply:
            reply = await event.get_reply_message()
            echo_targets.discard((owner_id, event.chat_id, reply.sender_id))
            await _smart_reply(event, f"🛑 Mirror Echo band ({reply.sender_id}).")
        else:
            for item in [x for x in echo_targets if x[0] == owner_id and x[1] == event.chat_id]:
                echo_targets.discard(item)
            await _smart_reply(event, "🛑 Is chat ke saare Mirror Echo band kar diye gaye hain.")

    @ubot.on(events.NewMessage(incoming=True))
    async def echo_watcher(event):
        if event.sender_id and (owner_id, event.chat_id, event.sender_id) in echo_targets:
            mirror_txt = (event.raw_text or "").strip()
            if not mirror_txt:
                return
            try:
                await event.reply(mirror_txt)
            except FloodWaitError as f:
                await asyncio.sleep(f.seconds + 0.5)
            except Exception:
                pass

    # 4A. OWNER + SUDO ONLY .tcschud RAID (MAX LIMIT 500)
    async def _tcschud_worker(r_key, target_chat, reply_to_id, mention_tag, count):
        try:
            for _ in range(count):
                if r_key not in active_raids:
                    break
                line = random.choice(TCS_CHUD_RAIDS)
                payload = _with_tag(line, mention_tag)
                try:
                    if reply_to_id:
                        await ubot.send_message(target_chat, payload, reply_to=reply_to_id)
                    else:
                        await ubot.send_message(target_chat, payload)
                except FloodWaitError as f:
                    await asyncio.sleep(f.seconds + 0.5)
                except Exception:
                    break
                await asyncio.sleep(0.2)
        finally:
            active_raids.discard(r_key)
            active_raid_tasks.pop(r_key, None)

    @ubot.on(events.NewMessage(pattern=r'^\.tcschud\b'))
    async def tcschud_cmd(event):
        if not is_owner_or_sudo(event.sender_id):
            return
        reply_to_id, mention_tag = await _extract_reply_target(event)
        parts = event.raw_text.split()
        count = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 25
        count = max(1, min(count, 500))

        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_tcschud_worker(r_key, event.chat_id, reply_to_id, mention_tag, count))
        active_raid_tasks[r_key] = task

    # 4AA. ALL HOSTED SESSIONS .tmkcchud RAID (MAX LIMIT 800)
    async def _tmkcchud_worker(r_key, target_chat, reply_to_id, mention_tag, count):
        try:
            pool = load_tmkc_lines() or ["Line 1", "Line 2"]
            for _ in range(count):
                if r_key not in active_raids:
                    break
                line = random.choice(pool)
                payload = _with_tag(line, mention_tag)
                try:
                    if reply_to_id:
                        await ubot.send_message(target_chat, payload, reply_to=reply_to_id)
                    else:
                        await ubot.send_message(target_chat, payload)
                except FloodWaitError as f:
                    await asyncio.sleep(f.seconds + 0.5)
                except Exception:
                    break
                await asyncio.sleep(0.25)
        finally:
            active_raids.discard(r_key)
            active_raid_tasks.pop(r_key, None)

    @ubot.on(events.NewMessage(pattern=r'^\.tmkcchud\b', outgoing=True))
    async def tmkcchud_cmd(event):
        reply_to_id, mention_tag = await _extract_reply_target(event)
        parts = event.raw_text.split()
        count = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 25
        count = max(1, min(count, 800))

        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_tmkcchud_worker(r_key, event.chat_id, reply_to_id, mention_tag, count))
        active_raid_tasks[r_key] = task

    # 4B. REPLY-TO-TAG HINDI ROAST (.hiraid [count]) & EMOJI RAID (.emjraid [count])
    async def _hiraid_worker(r_key, target_chat, reply_to_id, mention_tag, count):
        try:
            for _ in range(count):
                if r_key not in active_raids:
                    break
                line = random.choice(HINDI_ROAST_LINES)
                payload = _with_tag(line, mention_tag)
                try:
                    if reply_to_id:
                        await ubot.send_message(target_chat, payload, reply_to=reply_to_id)
                    else:
                        await ubot.send_message(target_chat, payload)
                except FloodWaitError as f:
                    await asyncio.sleep(f.seconds + 0.5)
                except Exception:
                    break
                await asyncio.sleep(0.35)
        finally:
            active_raids.discard(r_key)
            active_raid_tasks.pop(r_key, None)

    @ubot.on(events.NewMessage(pattern=r'^\.hiraid\b', outgoing=True))
    async def hiraid_cmd(event):
        reply_to_id, mention_tag = await _extract_reply_target(event)
        parts = event.raw_text.split()
        count = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 5
        count = max(1, min(count, 100))

        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_hiraid_worker(r_key, event.chat_id, reply_to_id, mention_tag, count))
        active_raid_tasks[r_key] = task

    async def _emjraid_worker(r_key, target_chat, reply_to_id, mention_tag, count):
        try:
            for _ in range(count):
                if r_key not in active_raids:
                    break
                emo = random.choice(EMJRAID_EMOJIS)
                payload = _with_tag(emo, mention_tag)
                try:
                    if reply_to_id:
                        await ubot.send_message(target_chat, payload, reply_to=reply_to_id)
                    else:
                        await ubot.send_message(target_chat, payload)
                except FloodWaitError as f:
                    await asyncio.sleep(f.seconds + 0.5)
                except Exception:
                    break
                await asyncio.sleep(0.3)
        finally:
            active_raids.discard(r_key)
            active_raid_tasks.pop(r_key, None)

    @ubot.on(events.NewMessage(pattern=r'^\.emjraid\b', outgoing=True))
    async def emjraid_cmd(event):
        reply_to_id, mention_tag = await _extract_reply_target(event)
        parts = event.raw_text.split()
        count = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 10
        count = max(1, min(count, 300))

        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_emjraid_worker(r_key, event.chat_id, reply_to_id, mention_tag, count))
        active_raid_tasks[r_key] = task

    # 5. SPAM / FASTSPAM / FLOOD / SLOWSPAM / REVSPAM (LIMIT 300)
    async def _spam_worker(r_key, target_chat, count, text, delay, reverse_text=False, reply_to_id=None, mention_tag=None):
        try:
            base_payload = text[::-1] if reverse_text else text
            payload = _with_tag(base_payload, mention_tag)
            for _ in range(count):
                if r_key not in active_raids:
                    break
                try:
                    if reply_to_id:
                        await ubot.send_message(target_chat, payload, reply_to=reply_to_id)
                    else:
                        await ubot.send_message(target_chat, payload)
                except FloodWaitError as f:
                    await asyncio.sleep(f.seconds + 0.5)
                except Exception:
                    break
                if delay > 0:
                    await asyncio.sleep(delay)
        finally:
            active_raids.discard(r_key)
            active_raid_tasks.pop(r_key, None)

    @ubot.on(events.NewMessage(pattern=r'^\.(spam|fastspam|flood|slowspam|revspam)\b', outgoing=True))
    async def spam_cmd_handler(event):
        cmd = event.pattern_match.group(1)
        parts = event.raw_text.split(maxsplit=2)
        if len(parts) < 3 or not parts[1].isdigit():
            await _smart_reply(event, f"ℹ️ Istemaal: .{cmd} [count] [text]")
            return
        count = max(1, min(int(parts[1]), 300))
        text = parts[2]
        delay_map = {
            "fastspam": 0.05,
            "flood": 0.15,
            "spam": 0.25,
            "slowspam": 1.5,
            "revspam": 0.2,
        }
        delay = delay_map.get(cmd, 0.25)
        reply_to_id, mention_tag = await _extract_reply_target(event)

        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_spam_worker(
            r_key, event.chat_id, count, text, delay,
            reverse_text=(cmd == "revspam"),
            reply_to_id=reply_to_id,
            mention_tag=mention_tag,
        ))
        active_raid_tasks[r_key] = task

    # 6. RAID & ONERAID (.raid / .oneraid — LIMIT 300)
    async def _basic_raid_worker(r_key, target_chat, reply_to, mention_tag, count, single_only=False):
        try:
            for _ in range(count):
                if r_key not in active_raids:
                    break
                msg = _with_tag(random.choice(SINGLE_GAALIS) if single_only else random.choice(GAALIS), mention_tag)
                try:
                    if reply_to:
                        await ubot.send_message(target_chat, msg, reply_to=reply_to)
                    else:
                        await ubot.send_message(target_chat, msg)
                except FloodWaitError as f:
                    await asyncio.sleep(f.seconds + 0.5)
                except Exception:
                    break
                await asyncio.sleep(0.2)
        finally:
            active_raids.discard(r_key)
            active_raid_tasks.pop(r_key, None)

    @ubot.on(events.NewMessage(pattern=r'^\.(raid|oneraid)\b', outgoing=True))
    async def basic_raid_handler(event):
        cmd = event.pattern_match.group(1)
        parts = event.raw_text.split(maxsplit=1)
        count = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 15
        count = max(1, min(count, 300))
        reply_to_id, mention_tag = await _extract_reply_target(event)

        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_basic_raid_worker(
            r_key, event.chat_id, reply_to_id, mention_tag, count, single_only=(cmd == "oneraid")
        ))
        active_raid_tasks[r_key] = task

    # 7. LANGUAGE RAIDS (.engraid / .praid / .braid — LIMIT 300)
    async def _multi_lang_raid_worker(r_key, target_chat, reply_to, mention_tag, count, pool):
        try:
            for _ in range(count):
                if r_key not in active_raids:
                    break
                msg = _with_tag(random.choice(pool), mention_tag)
                try:
                    if reply_to:
                        await ubot.send_message(target_chat, msg, reply_to=reply_to)
                    else:
                        await ubot.send_message(target_chat, msg)
                except FloodWaitError as f:
                    await asyncio.sleep(f.seconds + 0.5)
                except Exception:
                    break
                await asyncio.sleep(0.2)
        finally:
            active_raids.discard(r_key)
            active_raid_tasks.pop(r_key, None)

    @ubot.on(events.NewMessage(pattern=r'^\.(engraid|praid|braid)\b', outgoing=True))
    async def multi_lang_raid_handler(event):
        cmd = event.pattern_match.group(1)
        parts = event.raw_text.split(maxsplit=1)
        count = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 15
        count = max(1, min(count, 300))
        reply_to_id, mention_tag = await _extract_reply_target(event)

        pools = {
            "engraid": ENGLISH_RAIDS,
            "praid": PUNJABI_RAIDS,
            "braid": BENGALI_RAIDS,
        }
        pool = pools[cmd]

        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_multi_lang_raid_worker(r_key, event.chat_id, reply_to_id, mention_tag, count, pool))
        active_raid_tasks[r_key] = task

    # 8. STYLED, TAG & SPECIAL RAIDS
    def _build_raid_payload(mode, event, custom_text=None):
        if custom_text:
            return custom_text
        base = random.choice(GAALIS)
        if mode == "araid":
            return format_araid(base)
        if mode == "saraid":
            return format_saraid(random.choice(SINGLE_GAALIS))
        if mode == "oaraid":
            return format_oaraid(base)
        if mode == "faraid":
            return format_faraid(random.choice(SINGLE_GAALIS))
        if mode == "earaid":
            return random.choice(EARAID_LIST)
        if mode == "mraid":
            return random.choice(MULTI_LINE_RAIDS)
        if mode == "emoraid":
            return f"{random.choice(RAID_EMOJIS)} {base} {random.choice(RAID_EMOJIS)}"
        if mode == "capsraid":
            return base.upper()
        if mode == "tagraid":
            return f"{base} @everyone"
        if mode == "badaid":
            return f"═══『 ⚡ KASHYAP RAID ⚡ 』═══\n{base}\n════════════════════════════"
        if mode == "saraid2":
            return f"⚡ {format_saraid(random.choice(SINGLE_GAALIS))} ⚡"
        if mode == "ultraid":
            return f"🔥💣 {base.upper()} 💣🔥"
        if mode == "mixraid":
            choice = random.choice(["a", "s", "o", "f", "e", "m"])
            return _build_raid_payload({"a": "araid", "s": "saraid", "o": "oaraid", "f": "faraid", "e": "earaid", "m": "mraid"}[choice], event)
        return base

    async def _generic_raid_worker(r_key, target_chat, reply_to, mention_tag, count, mode, delay=0.2, custom_text=None):
        try:
            for _ in range(count):
                if r_key not in active_raids:
                    break
                payload = _with_tag(_build_raid_payload(mode, None, custom_text=custom_text), mention_tag)
                try:
                    if reply_to:
                        await ubot.send_message(target_chat, payload, reply_to=reply_to)
                    else:
                        await ubot.send_message(target_chat, payload)
                except FloodWaitError as f:
                    await asyncio.sleep(f.seconds + 0.5)
                except Exception:
                    break
                if delay > 0:
                    await asyncio.sleep(delay)
        finally:
            active_raids.discard(r_key)
            active_raid_tasks.pop(r_key, None)

    @ubot.on(events.NewMessage(pattern=r'^\.(araid|saraid|oaraid|faraid|earaid|mraid|emoraid|mixraid|tagraid|capsraid|slowraid|badaid|saraid2|ultraid)\b', outgoing=True))
    async def styled_raid_handler(event):
        cmd = event.pattern_match.group(1)
        parts = event.raw_text.split(maxsplit=1)
        default_cnt = 10 if cmd in ("mixraid", "tagraid", "capsraid", "slowraid") else 15
        max_cnt = 300
        count = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else default_cnt
        count = max(1, min(count, max_cnt))
        delay = 1.2 if cmd == "slowraid" else 0.22
        reply_to_id, mention_tag = await _extract_reply_target(event)

        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_generic_raid_worker(
            r_key, event.chat_id, reply_to_id, mention_tag, count, cmd, delay=delay
        ))
        active_raid_tasks[r_key] = task

    @ubot.on(events.NewMessage(pattern=r'^\.delayraid\b', outgoing=True))
    async def delayraid_handler(event):
        parts = event.raw_text.split()
        if len(parts) < 3:
            await _smart_reply(event, "ℹ️ Istemaal: .delayraid [sec] [count]")
            return
        try:
            delay = max(0.1, min(float(parts[1]), 60.0))
            count = max(1, min(int(parts[2]), 300))
        except ValueError:
            await _smart_reply(event, "❌ Delay aur count number mein dein.")
            return
        reply_to_id, mention_tag = await _extract_reply_target(event)

        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_generic_raid_worker(
            r_key, event.chat_id, reply_to_id, mention_tag, count, "raid", delay=delay
        ))
        active_raid_tasks[r_key] = task

    @ubot.on(events.NewMessage(pattern=r'^\.emojispam\b', outgoing=True))
    async def emojispam_handler(event):
        parts = event.raw_text.split(maxsplit=3)
        if len(parts) < 4 or not parts[1].isdigit():
            await _smart_reply(event, "ℹ️ Istemaal: .emojispam [count] [emoji] [text]")
            return
        count = max(1, min(int(parts[1]), 300))
        emo = parts[2]
        txt = f"{emo} {parts[3]} {emo}"
        reply_to_id, mention_tag = await _extract_reply_target(event)
        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_spam_worker(
            r_key, event.chat_id, count, txt, 0.15, reply_to_id=reply_to_id, mention_tag=mention_tag
        ))
        active_raid_tasks[r_key] = task

    @ubot.on(events.NewMessage(pattern=r'^\.dmraid\b', outgoing=True))
    async def dmraid_handler(event):
        parts = event.raw_text.split(maxsplit=1)
        count = max(1, min(int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 10, 300))
        target_id = None
        if event.is_reply:
            rep = await event.get_reply_message()
            target_id = rep.sender_id
        elif event.is_private:
            target_id = event.chat_id
        if not target_id:
            await _smart_reply(event, "ℹ️ DM ya reply se .dmraid [count] chalayein.")
            return
        r_key = _rkey(target_id)
        active_raids.add(r_key)
        await _saved_report(event, f"DM RAID STARTED: {count} msgs -> {target_id}")
        try:
            for _ in range(count):
                if r_key not in active_raids:
                    break
                try:
                    await ubot.send_message(target_id, random.choice(GAALIS))
                except FloodWaitError as f:
                    await asyncio.sleep(f.seconds + 0.5)
                except Exception:
                    break
                await asyncio.sleep(0.35)
        finally:
            active_raids.discard(r_key)

    async def _onetagall_worker(r_key, target_chat, custom_text, mode="onetagall", delay=1.2):
        try:
            async for user in ubot.iter_participants(target_chat, limit=300):
                if r_key not in active_raids:
                    break
                if getattr(user, "bot", False) or getattr(user, "deleted", False):
                    continue
                if getattr(user, "id", None) == owner_id:
                    continue
                name = (getattr(user, "first_name", None) or getattr(user, "username", None) or "User").strip()
                mention = f"[{name}](tg://user?id={user.id})"
                base_line = custom_text
                if mode == "onetagallgm":
                    base_line = custom_text or random.choice(GM_LINES_15)
                elif mode == "onetagallgn":
                    base_line = custom_text or random.choice(GN_LINES_15)
                elif mode == "gmtag":
                    base_line = random.choice(GM_LINES_15) + (f" {custom_text}" if custom_text else "")
                elif mode == "gntag":
                    base_line = random.choice(GN_LINES_15) + (f" {custom_text}" if custom_text else "")
                elif mode == "shtag":
                    base_line = random.choice(SHAYARI_LINES_15) + (f" {custom_text}" if custom_text else "")
                elif mode == "emojitag":
                    base_line = f"{random.choice(EMJRAID_EMOJIS)} {custom_text}".strip()
                elif mode == "randomtag":
                    base_line = f"{random.choice(RAID_EMOJIS)} {custom_text}".strip()
                elif mode == "vctag":
                    base_line = f"🎙️ {custom_text or 'VC Join Karo!'}"
                payload = f"{base_line} {mention}".strip() if base_line else mention
                try:
                    await ubot.send_message(target_chat, payload)
                except FloodWaitError as f:
                    await asyncio.sleep(f.seconds + 0.5)
                    try:
                        await ubot.send_message(target_chat, payload)
                    except Exception:
                        break
                except Exception:
                    break
                await asyncio.sleep(delay)
        finally:
            active_raids.discard(r_key)
            active_raid_tasks.pop(r_key, None)

    @ubot.on(events.NewMessage(pattern=r'^\.(onetagall|onetagallgm|onetagallgn|onetag|emojitag|randomtag|vctag|gntag|gmtag|shtag)(?:\s+([\s\S]+))?$', outgoing=True))
    async def onetagall_suite_cmd(event):
        if event.is_private:
            await _smart_reply(event, "ℹ️ Tagall commands group/channel chat mein chalayein.")
            return
        mode = event.pattern_match.group(1)
        custom_text = (event.pattern_match.group(2) or "").strip()
        if not custom_text and event.is_reply:
            rep = await event.get_reply_message()
            custom_text = (rep.raw_text or "").strip() if rep else ""
        if mode in ("onetagall", "onetag", "emojitag", "randomtag") and not custom_text:
            await _smart_reply(event, f"ℹ️ Istemaal: .{mode} jo bolna hai wo likhein.")
            return
        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_onetagall_worker(r_key, event.chat_id, custom_text, mode=mode, delay=1.2))
        active_raid_tasks[r_key] = task

    @ubot.on(events.NewMessage(pattern=r'^\.auto\b', outgoing=True))
    async def auto_link_handler(event):
        parts = event.raw_text.split()
        if len(parts) < 3 or not parts[2].isdigit():
            await _smart_reply(event, "ℹ️ Istemaal: .auto [link] [count]")
            return
        link = parts[1]
        count = max(1, min(int(parts[2]), 300))
        reply_to_id, mention_tag = await _extract_reply_target(event)
        r_key = _rkey(event.chat_id)
        if r_key in active_raid_tasks:
            active_raid_tasks[r_key].cancel()
        active_raids.add(r_key)
        task = asyncio.create_task(_spam_worker(
            r_key, event.chat_id, count, f"⚡ {link} ⚡", 0.3, reply_to_id=reply_to_id, mention_tag=mention_tag
        ))
        active_raid_tasks[r_key] = task

    @ubot.on(events.NewMessage(pattern=r'^\.chup$', outgoing=True))
    async def chup_cmd(event):
        if event.is_reply:
            rep = await event.get_reply_message()
            if rep.sender_id:
                chup_muted_users.add(rep.sender_id)
                await _smart_reply(event, f"🤫 CHUP COMMAND: TARGET SILENCED ({rep.sender_id})")
        else:
            await _smart_reply(event, "⚠️ CHUP COMMAND FAILED: KISI MESSAGE PAR REPLY KARKE .chup LIKHEIN.")

    @ubot.on(events.NewMessage(pattern=r'^\.bol$', outgoing=True))
    async def bol_cmd(event):
        if event.is_reply:
            rep = await event.get_reply_message()
            chup_muted_users.discard(rep.sender_id)
            await _smart_reply(event, f"🗣️ BOL COMMAND: TARGET UNSILENCED ({rep.sender_id})")
        else:
            chup_muted_users.clear()
            await _smart_reply(event, "🗣️ BOL COMMAND: CHUP LIST CLEARED.")

    @ubot.on(events.NewMessage(incoming=True))
    async def chup_watcher(event):
        if event.sender_id and event.sender_id in chup_muted_users:
            try:
                await event.delete()
            except Exception:
                pass

    # 9. HACK & ANIMATION (50s HACKS + ANIMATION SUITE INCLUDED)
    async def _run_50s_hack(event, title, stages):
        try:
            msg = await ubot.send_message(event.chat_id, f"⚡ **{title} INITIATED (50s)...**")
        except Exception:
            return
        total = 50
        step_dur = 2.0
        steps_count = int(total / step_dur)
        for i in range(steps_count):
            pct = min(100, int(((i + 1) / steps_count) * 100))
            bar_len = 12
            filled = int((pct / 100) * bar_len)
            bar = "█" * filled + "░" * (bar_len - filled)
            stage_line = stages[i % len(stages)]
            try:
                await msg.edit(
                    f"┏━「 💀 **{title}** 」━┓\n"
                    f"┃ • **STATUS:** `{stage_line}`\n"
                    f"┃ • **PROGRESS:** `[{bar}] {pct}%`\n"
                    f"┃ • **TIME:** `{(i+1)*2}s / 50s`\n"
                    f"┗━━━━━━━━━━━━━━━━━━━━━━━━━┛"
                )
            except FloodWaitError as f:
                await asyncio.sleep(f.seconds + 0.5)
            except Exception:
                pass
            await asyncio.sleep(step_dur)
        try:
            await msg.edit(f"✅ **{title} COMPLETE (50s) — BY {OWNER_NAME}!**")
        except Exception:
            pass

    @ubot.on(events.NewMessage(pattern=r'^\.(netghost|rootkit|cryptohack|zeroday)$', outgoing=True))
    async def hack_50s_handler(event):
        cmd = event.pattern_match.group(1).upper()
        pools = {
            "NETGHOST": ["GHOSTING SOCKET", "SPOOFING NODE", "BYPASSING RELAY", "MASKING TRACE"],
            "ROOTKIT": ["MOUNTING KERNEL HOOK", "ELEVATING PRIVILEGES", "HIDING PROCESS", "INJECTING MODULE"],
            "CRYPTOHACK": ["PROBING CIPHER", "TESTING KEYSPACE", "DECRYPTING BLOCKS", "VERIFYING HASH"],
            "ZERODAY": ["SCANNING EXPLOIT", "CRAFTING PAYLOAD", "TRIGGERING VECTOR", "GAINING SHELL"],
        }
        await _run_50s_hack(event, cmd, pools[cmd])

    @ubot.on(events.NewMessage(pattern=r'^\.animation$', outgoing=True))
    async def animation_menu_cmd(event):
        menu_txt = (
            "🎬 **KASHYAP ANIMATION MENU**\n"
            "• `.hack` • `.matrix` • `.scan` • `.loading` • `.boom` • `.fbi` • `.fuck`\n"
            "• `.dino` • `.santet` • `.gabut` • `.brain` • `.tembak` • `.helikopter` • `.pat` • `.kiss`\n"
            "• `.kontol` • `.penis` • `.bundir` • `.y` • `.awk` • `.nah` • `.ajg` • `.babi`\n"
            "• `.bruteforce [1-50]` • `.packetflood [1-50]` • `.sysbreach [1-50]` • `.pulse [1-50]` • `.countanim [1-50]` • `.glitch [1-50]` • `.type [text]`"
        )
        await _chat_speak(event, menu_txt)

    @ubot.on(events.NewMessage(pattern=r'^\.(hack|matrix|scan|loading|boom|fbi|fuck|dino|santet|gabut|brain|tembak|helikopter|pat|kiss|kontol|penis|bundir|y|awk|nah|ajg|babi)$', outgoing=True))
    async def quick_anim_handler(event):
        cmd = event.pattern_match.group(1)
        frames_map = {
            "hack": ["💻 `Connecting to target...`", "🔓 `Bypassing firewall... 45%`", "📂 `Dumping packets... 88%`", "✅ `Access simulated — KASHYAP USERBOT`"],
            "matrix": ["🟩 `01010110 10010110`", "🟩 `11001010 00110101`", "🟩 `SYSTEM MATRIX SYNCED`"],
            "scan": ["🔍 `Scanning open ports...`", "📡 `Checking latency & routes...`", "✅ `Scan complete.`"],
            "loading": ["⏳ `Loading modules... [██░░░░░░░░] 20%`", "⏳ `Loading modules... [██████░░░░] 60%`", "✅ `Ready!`"],
            "boom": ["💣 `Fuse lit... 3`", "💥 `Fuse lit... 2`", "🔥 `Fuse lit... 1`", "💥💥 **BOOOM!** 💥💥"],
            "fbi": ["🚨 `FBI OPEN UP` 🚨", "🚔 `PERIMETER LOCKED` 🚔", "✅ `TARGET SECURED`"],
            "fuck": ["🖕 `🖕🖕🖕`", "🔥 `🖕🖕🖕🖕🖕`", "⚡ `DONE`"],
            "dino": ["🦖 `... 🏃💨`", "🦖 `💨 ... 🏃`", "✅ `DINO CHASE COMPLETE`"],
            "santet": ["🕯️ `SANTET RITUAL STARTED...`", "🔮 `CHANNELING SIGNAL...`", "✅ `SANTET ANIMATION DONE`"],
            "gabut": ["🌀 `GABUT MODE ON...`", "🎲 `RANDOMIZING FRAMES...`", "✅ `GABUT COMPLETE`"],
            "brain": ["🧠 `BRAIN LOADING...`", "⚡🧠⚡ `OVERCLOCKED`", "🧠✨ `100% IQ`"],
            "tembak": ["🔫 `AIMING...`", "💥 `BANG BANG!`", "🎯 `TARGET HIT`"],
            "helikopter": ["🚁 `ROTOR STARTING...`", "🚁💨 `TAKING OFF...`", "✅ `HELIKOPTER LANDED`"],
            "pat": ["🤗 `PAT PAT...`", "💛 `NICE JOB`", "✨ `PAT DONE`"],
            "kiss": ["😘 `MUAH...`", "💋 `KISS SENT`", "💖 `DONE`"],
            "kontol": ["8=D", "8==D", "8===D", "8====D", "8=====D💦"],
            "penis": ["(  )(  )", "( . )( . )", "( • )( • )", "( 🔥 )( 🔥 )"],
            "bundir": ["🪢 `PREPARING...`", "😵 `SWINGING...`", "💀 `GAME OVER`"],
            "y": ["🇾 `Y...`", "🇾🇪 `YES...`", "✅ `Y CONFIRMED`"],
            "awk": ["😳 `AWKWARD...`", "🫠 `AWKWARD SILENCE...`", "😅 `CRINGE LEVEL MAX`"],
            "nah": ["🙅 `NAH...`", "🚫 `NOPE...`", "❌ `NAH BRO`"],
            "ajg": ["🐶 `GUK GUK...`", "🦴 `WOOF...`", "🐾 `AJG MODE`"],
            "babi": ["🐷 `OINK OINK...`", "🐽 `SNORT...`", "🐖 `BABI MODE`"],
        }
        try:
            msg = await ubot.send_message(event.chat_id, frames_map[cmd][0])
        except Exception:
            return
        for fr in frames_map[cmd][1:]:
            await asyncio.sleep(0.7)
            try:
                await msg.edit(fr)
            except FloodWaitError as f:
                await asyncio.sleep(f.seconds + 0.5)
            except Exception:
                pass

    @ubot.on(events.NewMessage(pattern=r'^\.(bruteforce|packetflood|sysbreach|pulse|countanim|glitch)\b', outgoing=True))
    async def iter_anim_handler(event):
        cmd = event.pattern_match.group(1)
        parts = event.raw_text.split(maxsplit=1)
        n = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 10
        n = max(1, min(n, 50))
        try:
            msg = await ubot.send_message(event.chat_id, f"⚡ `{cmd.upper()}` starting ({n} steps)...")
        except Exception:
            return
        for i in range(1, n + 1):
            if cmd == "glitch":
                txt = f"⚡ `GLITCH_{i}x#$_%@{random.randint(10,99)}`"
            elif cmd == "pulse":
                txt = f"💓 `PULSE [{i}/{n}]` {'♥' * ((i % 5) + 1)}"
            elif cmd == "countanim":
                txt = f"🔢 **COUNT:** `{i}` / `{n}`"
            else:
                txt = f"⚙️ `{cmd.upper()}` step `{i}/{n}`..."
            try:
                await msg.edit(txt)
            except FloodWaitError as f:
                await asyncio.sleep(f.seconds + 0.5)
            except Exception:
                pass
            await asyncio.sleep(0.35)
        try:
            await msg.edit(f"✅ `{cmd.upper()}` finished ({n} steps).")
        except Exception:
            pass

    @ubot.on(events.NewMessage(pattern=r'^\.type\b', outgoing=True))
    async def type_anim_handler(event):
        parts = event.raw_text.split(maxsplit=1)
        if len(parts) < 2 or not parts[1].strip():
            await _chat_speak(event, "ℹ️ **Istemaal:** `.type [text]`")
            return
        full = parts[1].strip()
        step = max(1, len(full) // 8)
        try:
            msg = await ubot.send_message(event.chat_id, "▌")
        except Exception:
            return
        for idx in range(step, len(full) + 1, step):
            try:
                await msg.edit(f"{full[:idx]}▌")
            except FloodWaitError as f:
                await asyncio.sleep(f.seconds + 0.5)
            except Exception:
                pass
            await asyncio.sleep(0.25)
        try:
            await msg.edit(full)
        except Exception:
            pass

    # 10. GROUP, ADMIN, CLONE, RENAME/PIC, KICKME, DELME, FWD & AUTOPIN
    @ubot.on(events.NewMessage(pattern=r'^\.(ban|unban|kick|mute|unmute)\b', outgoing=True))
    async def admin_mod_handler(event):
        cmd = event.pattern_match.group(1)
        if event.is_private:
            await _smart_reply(event, "ℹ️ Yeh command group/supergroup mein chalayein.")
            return
        target = await _target_entity_from_event(event)
        if not target:
            await _smart_reply(event, f"ℹ️ Istemaal: Reply karein ya .{cmd} @username/id likhein.")
            return
        try:
            if cmd == "ban":
                await ubot.edit_permissions(event.chat_id, target, view_messages=False)
                await _smart_reply(event, "🔨 User ban kar diya gaya.")
            elif cmd == "unban":
                await ubot.edit_permissions(event.chat_id, target, view_messages=True)
                await _smart_reply(event, "✅ User unban ho gaya.")
            elif cmd == "kick":
                await ubot.kick_participant(event.chat_id, target)
                await _smart_reply(event, "👢 User kick kar diya gaya.")
            elif cmd == "mute":
                await ubot.edit_permissions(event.chat_id, target, send_messages=False)
                await _smart_reply(event, "🔇 User mute kar diya gaya.")
            elif cmd == "unmute":
                await ubot.edit_permissions(event.chat_id, target, send_messages=True)
                await _smart_reply(event, "🔊 User unmute ho gaya.")
        except Exception as e:
            await _smart_reply(event, f"❌ Admin action fail: {e}")

    @ubot.on(events.NewMessage(pattern=r'^\.(pin|unpin)$', outgoing=True))
    async def pin_unpin_handler(event):
        cmd = event.pattern_match.group(1)
        if not event.is_reply:
            await _smart_reply(event, f"ℹ️ Message par reply karke .{cmd} likhein.")
            return
        rep = await event.get_reply_message()
        try:
            if cmd == "pin":
                await ubot.pin_message(event.chat_id, rep.id, notify=False)
                await _smart_reply(event, "📌 Message pin kar diya gaya.")
            else:
                await ubot.unpin_message(event.chat_id, rep.id)
                await _smart_reply(event, "📍 Message unpin kar diya gaya.")
        except Exception as e:
            await _smart_reply(event, f"❌ Pin/Unpin fail: {e}")

    @ubot.on(events.NewMessage(pattern=r'^\.del$', outgoing=True))
    async def del_msg_handler(event):
        if event.is_reply:
            rep = await event.get_reply_message()
            try:
                await rep.delete()
            except Exception:
                pass
        await _stealth_delete(event)

    @ubot.on(events.NewMessage(pattern=r'^\.delme$', outgoing=True))
    async def delme_msg_handler(event):
        await _stealth_delete(event)
        if event.is_reply:
            rep = await event.get_reply_message()
            if rep and rep.out:
                try:
                    await rep.delete()
                except Exception:
                    pass

    @ubot.on(events.NewMessage(pattern=r'^\.fwd$', outgoing=True))
    async def fwd_msg_handler(event):
        if not event.is_reply:
            await _smart_reply(event, "ℹ️ Kisi message par reply karke .fwd likhein.")
            return
        rep = await event.get_reply_message()
        try:
            await ubot.forward_messages(event.chat_id, rep)
        except Exception as e:
            await _smart_reply(event, f"❌ Forward fail: {e}")

    @ubot.on(events.NewMessage(pattern=r'^\.kickme$', outgoing=True))
    async def kickme_handler(event):
        if event.is_private:
            await _smart_reply(event, "ℹ️ Group/channel mein .kickme chalayein.")
            return
        try:
            ent = await ubot.get_entity(event.chat_id)
            await ubot(LeaveChannelRequest(channel=ent))
            await _smart_reply(event, f"👋 Group leave ho gaya ({event.chat_id}).")
        except Exception as e:
            await _smart_reply(event, f"❌ Leave fail: {e}")

    @ubot.on(events.NewMessage(pattern=r'^\.invite$', outgoing=True))
    async def invite_link_handler(event):
        if event.is_private:
            await _smart_reply(event, "ℹ️ Group/channel mein .invite chalayein.")
            return
        try:
            exp = await ubot(ExportChatInviteRequest(peer=event.chat_id))
            await _smart_reply(event, f"🔗 Invite Link: {exp.link}")
        except Exception as e:
            await _smart_reply(event, f"❌ Link nahi ban saka: {e}")

    @ubot.on(events.NewMessage(pattern=r'^\.purge\b', outgoing=True))
    async def purge_handler(event):
        parts = event.raw_text.split()
        limit = int(parts[1]) if len(parts) > 1 and parts[1].isdigit() else 15
        limit = max(1, min(limit, 100))
        ids = []
        async for m in ubot.iter_messages(event.chat_id, limit=limit, max_id=event.id):
            ids.append(m.id)
        ids.append(event.id)
        try:
            await ubot.delete_messages(event.chat_id, ids)
        except Exception as e:
            await _smart_reply(event, f"❌ Purge fail: {e}")

    @ubot.on(events.NewMessage(pattern=r'^\.clone\b', outgoing=True))
    async def clone_profile_handler(event):
        target = await _target_entity_from_event(event)
        if not target:
            await _smart_reply(event, "ℹ️ Istemaal: Reply karein ya .clone @username/id likhein.")
            return
        tmp_path = None
        try:
            me = await ubot.get_me()
            full_me = await ubot(GetFullUserRequest(me.id))
            about_me = getattr(getattr(full_me, "full_user", None), "about", "") or ""
            my_photos = await ubot.get_profile_photos(me.id, limit=1)
            uploaded_my_photo = None
            if my_photos:
                tmp_me = tempfile.NamedTemporaryFile(suffix=".jpg", delete=False)
                tmp_me.close()
                dl_me = await ubot.download_media(my_photos[0], file=tmp_me.name)
                if dl_me and os.path.exists(dl_me):
                    uploaded_my_photo = await ubot.upload_file(dl_me)
                try:
                    if os.path.exists(tmp_me.name):
                        os.remove(tmp_me.name)
                except Exception:
                    pass

            clone_backups[owner_id] = {
                "first_name": getattr(me, "first_name", "") or "User",
                "last_name": getattr(me, "last_name", "") or "",
                "about": about_me,
                "uploaded_photo": uploaded_my_photo,
            }

            full_t = await ubot(GetFullUserRequest(target.id))
            t_first = getattr(target, "first_name", "") or "User"
            t_last = getattr(target, "last_name", "") or ""
            t_about = (getattr(getattr(full_t, "full_user", None), "about", "") or "")[:70]

            await ubot(UpdateProfileRequest(first_name=t_first, last_name=t_last, about=t_about))

            t_photos = await ubot.get_profile_photos(target.id, limit=1)
            if t_photos:
                tmp_f = tempfile.NamedTemporaryFile(suffix=".jpg", delete=False)
                tmp_f.close()
                tmp_path = tmp_f.name
                dl = await ubot.download_media(t_photos[0], file=tmp_path)
                if dl and os.path.exists(dl):
                    up_file = await ubot.upload_file(dl)
                    await ubot(UploadProfilePhotoRequest(file=up_file))

            await _smart_reply(event, f"🧬 Profile clone ho gaya: {t_first}")
        except Exception as e:
            await _smart_reply(event, f"❌ Clone fail: {e}")
        finally:
            if tmp_path and os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except Exception:
                    pass

    @ubot.on(events.NewMessage(pattern=r'^\.rmclone$', outgoing=True))
    async def rmclone_profile_handler(event):
        bak = clone_backups.get(owner_id)
        if not bak:
            await _smart_reply(event, "ℹ️ Koi clone backup saved nahi hai.")
            return
        try:
            await ubot(UpdateProfileRequest(
                first_name=bak["first_name"],
                last_name=bak["last_name"],
                about=bak["about"][:70]
            ))
            me = await ubot.get_me()
            cur_photos = await ubot.get_profile_photos(me.id, limit=1)
            if cur_photos:
                await ubot(DeletePhotosRequest(id=cur_photos))
            if bak.get("uploaded_photo"):
                await ubot(UploadProfilePhotoRequest(file=bak["uploaded_photo"]))
            await _smart_reply(event, "♻️ Original profile restore ho gaya.")
        except Exception as e:
            await _smart_reply(event, f"❌ Restore fail: {e}")

    @ubot.on(events.NewMessage(pattern=r'^\.nc\b', outgoing=True))
    async def rename_chat_handler(event):
        if event.is_private:
            await _smart_reply(event, "ℹ️ Group/channel mein .nc <name> chalayein.")
            return
        parts = event.raw_text.split(maxsplit=1)
        if len(parts) < 2 or not parts[1].strip():
            await _smart_reply(event, "ℹ️ Istemaal: .nc <new group name>")
            return
        new_title = parts[1].strip()
        try:
            await ubot(EditTitleRequest(channel=event.chat_id, title=new_title))
            await _smart_reply(event, f"✏️ Group naam badal gaya: {new_title}")
        except Exception as e:
            await _smart_reply(event, f"❌ Rename fail: {e}")

    @ubot.on(events.NewMessage(pattern=r'^\.setpic$', outgoing=True))
    async def set_group_pic_handler(event):
        if event.is_private:
            await _smart_reply(event, "ℹ️ Group/channel mein .setpic chalayein.")
            return
        media_msg = event if event.media else (await event.get_reply_message() if event.is_reply else None)
        if not media_msg or not media_msg.media:
            await _smart_reply(event, "ℹ️ Photo ke saath .setpic bhejein ya photo par reply karein.")
            return
        tmp_path = None
        try:
            tmp_f = tempfile.NamedTemporaryFile(suffix=".jpg", delete=False)
            tmp_f.close()
            tmp_path = tmp_f.name
            dl = await ubot.download_media(media_msg.media, file=tmp_path)
            if not dl or not os.path.exists(dl):
                await _smart_reply(event, "❌ Photo download nahi ho saki.")
                return
            up_file = await ubot.upload_file(dl)
            await ubot(EditPhotoRequest(channel=event.chat_id, photo=up_file))
            await _smart_reply(event, "🖼️ Group photo update ho gayi.")
        except Exception as e:
            await _smart_reply(event, f"❌ Setpic fail: {e}")
        finally:
            if tmp_path and os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except Exception:
                    pass

    @ubot.on(events.NewMessage(pattern=r'^\.autopin\b', outgoing=True))
    async def autopin_handler(event):
        parts = event.raw_text.split()
        if len(parts) < 2:
            await _smart_reply(event, "ℹ️ Istemaal: .autopin on [chat_id] ya .autopin off [chat_id]")
            return
        mode = parts[1].lower()
        cid = int(parts[2]) if len(parts) > 2 and parts[2].lstrip("-").isdigit() else event.chat_id
        if mode == "on":
            autopin_chats.add(_rkey(cid))
            await _smart_reply(event, f"📌 AutoPin ON ({cid}).")
        elif mode == "off":
            autopin_chats.discard(_rkey(cid))
            await _smart_reply(event, f"📍 AutoPin OFF ({cid}).")
        else:
            await _smart_reply(event, "ℹ️ Istemaal: .autopin on|off [chat_id]")

    @ubot.on(events.NewMessage(pattern=r'^\.dmautopin\b', outgoing=True))
    async def dm_autopin_handler(event):
        parts = event.raw_text.split()
        if len(parts) < 2:
            await _smart_reply(event, "ℹ️ Istemaal: .dmautopin on|off [user_id]")
            return
        mode = parts[1].lower()
        tid = int(parts[2]) if len(parts) > 2 and parts[2].isdigit() else (event.chat_id if event.is_private else None)
        if not tid:
            await _smart_reply(event, "ℹ️ DM mein chalayein ya user_id dein.")
            return
        if mode == "on":
            dm_autopin_targets.add(_rkey(tid))
            await _smart_reply(event, f"📌 DM AutoPin ON ({tid}).")
        elif mode == "off":
            dm_autopin_targets.discard(_rkey(tid))
            await _smart_reply(event, f"📍 DM AutoPin OFF ({tid}).")

    @ubot.on(events.NewMessage(incoming=True))
    async def autopin_incoming_watcher(event):
        if _rkey(event.chat_id) in autopin_chats or (event.is_private and _rkey(event.sender_id) in dm_autopin_targets):
            try:
                await ubot.pin_message(event.chat_id, event.id, notify=False)
            except Exception:
                pass

    @ubot.on(events.NewMessage(pattern=r'^\.(tagall|admins|bots|pingall)\b', outgoing=True))
    async def tag_list_handler(event):
        cmd = event.pattern_match.group(1)
        if event.is_private:
            await _smart_reply(event, "ℹ️ Group/channel mein chalayein.")
            return
        parts = event.raw_text.split(maxsplit=1)
        extra = parts[1].strip() if len(parts) > 1 else ""
        mentions = []
        filter_arg = ChannelParticipantsAdmins if cmd == "admins" else (ChannelParticipantsBots if cmd == "bots" else None)
        async for u in ubot.iter_participants(event.chat_id, filter=filter_arg, limit=80):
            if getattr(u, "deleted", False):
                continue
            name = (getattr(u, "first_name", None) or getattr(u, "username", None) or "User").strip()
            mentions.append(f"[{name}](tg://user?id={u.id})")
        if not mentions:
            await _smart_reply(event, "ℹ️ Koi member list mein nahi mila.")
            return
        for i in range(0, len(mentions), 8):
            chunk = " • ".join(mentions[i:i + 8])
            line = f"{extra}\n{chunk}" if extra else chunk
            await ubot.send_message(event.chat_id, line)
            await asyncio.sleep(0.7)

    # 11. DM (FIRST MSG + EVERY 19TH MSG), REACT, SAY30 & CONTROL
    @ubot.on(events.NewMessage(pattern=r'^\.dmblock\s+(on|off)$', outgoing=True))
    async def dmblock_cmd(event):
        mode = event.pattern_match.group(1).lower()
        dm_block_enabled[owner_id] = (mode == "on")
        await _smart_reply(event, f"🛡️ DM Auto-Block {mode.upper()}.")

    @ubot.on(events.NewMessage(pattern=r'^\.dmwelcome\s+(on|off|reset)$', outgoing=True))
    async def dmwelcome_cmd(event):
        mode = event.pattern_match.group(1).lower()
        if mode == "on":
            dm_welcome_enabled[owner_id] = True
            await _smart_reply(event, "✅ DM Auto-Welcome ON.")
        elif mode == "off":
            dm_welcome_enabled[owner_id] = False
            await _smart_reply(event, "🛑 DM Auto-Welcome OFF.")
        else:
            dm_welcomed_users[owner_id] = set()
            dm_msg_counts[owner_id] = {}
            await _smart_reply(event, "🔄 DM Welcome list aur message count reset ho gayi.")

    @ubot.on(events.NewMessage(pattern=r'^\.dmcount$', outgoing=True))
    async def dmcount_cmd(event):
        if not event.is_private:
            await _smart_reply(event, "ℹ️ DM chat mein .dmcount chalayein.")
            return
        cnt = dm_msg_counts.setdefault(owner_id, {}).get(event.chat_id, 0)
        await _smart_reply(event, f"💬 Is DM user ke total messages: {cnt}")

    @ubot.on(events.NewMessage(pattern=r'^\.resetdm$', outgoing=True))
    async def resetdm_cmd(event):
        if not event.is_private:
            await _smart_reply(event, "ℹ️ DM chat mein .resetdm chalayein.")
            return
        dm_msg_counts.setdefault(owner_id, {})[event.chat_id] = 0
        dm_welcomed_users.setdefault(owner_id, set()).discard(event.chat_id)
        await _smart_reply(event, "🔄 Is DM user ka counter aur welcome reset ho gaya.")

    @ubot.on(events.NewMessage(pattern=r'^\.dmmute$', outgoing=True))
    async def dmmute_cmd(event):
        if not event.is_private:
            await _smart_reply(event, "ℹ️ DM chat mein .dmmute chalayein.")
            return
        dm_muted_users[owner_id].add(event.chat_id)
        await _smart_reply(event, "🔇 Is DM user ke messages auto-delete honge.")

    @ubot.on(events.NewMessage(pattern=r'^\.undmmute$', outgoing=True))
    async def undmmute_cmd(event):
        if not event.is_private:
            await _smart_reply(event, "ℹ️ DM chat mein .undmmute chalayein.")
            return
        dm_muted_users[owner_id].discard(event.chat_id)
        await _smart_reply(event, "🔊 Is DM user ka mute hata diya gaya.")

    @ubot.on(events.NewMessage(incoming=True, func=lambda e: e.is_private))
    async def dm_incoming_handler(event):
        sid = event.sender_id
        if not sid or sid == owner_id:
            return
        if sid in dm_muted_users.get(owner_id, set()):
            try:
                await event.delete()
            except Exception:
                pass
            return
        if dm_block_enabled.get(owner_id, False):
            try:
                await ubot(BlockRequest(id=sid))
            except Exception:
                pass
            return

        user_counts = dm_msg_counts.setdefault(owner_id, {})
        current_count = user_counts.get(sid, 0) + 1
        user_counts[sid] = current_count

        if owner_id in afk_status:
            try:
                await event.reply(f"💤 **@USER ABHI OFFLINE HAI🥀 AAYENGE TO AAP KE MSG KA REPLY JARUR DENGE DM KR NE KE LIYE DHYANWAD❤️☺️:** `{afk_status[owner_id]}`")
            except Exception:
                pass

        if dm_welcome_enabled.get(owner_id, True):
            seen = dm_welcomed_users.setdefault(owner_id, set())
            if sid not in seen or current_count % 19 == 0:
                seen.add(sid)
                try:
                    await event.reply("𝓗𝓲, 𝓫𝓪𝓽𝓲𝔂𝓮 !! 𝓴𝔂𝓪 𝓼𝓬𝓮𝓷𝓮 𝓱𝓪𝓲? 𝓑𝓲𝓷𝓪 𝓴𝓪𝓪𝓶 𝓴𝓮 𝓽𝓸 𝓴𝓸𝓲 𝔂𝓪𝓪𝓭 𝓷𝓪𝓱𝓲 𝓴𝓪𝓻𝓽𝓪 🙃")
                except Exception:
                    pass

    async def _say30_worker(key, target_chat, text):
        try:
            while True:
                await asyncio.sleep(1800)
                await ubot.send_message(target_chat, text)
        except asyncio.CancelledError:
            pass
        finally:
            interval_30m_tasks.pop(key, None)

    @ubot.on(events.NewMessage(pattern=r'^\.say30\b', outgoing=True))
    async def say30_cmd(event):
        parts = event.raw_text.split(maxsplit=1)
        if len(parts) < 2 or not parts[1].strip():
            await _smart_reply(event, "ℹ️ Istemaal: .say30 [text]")
            return
        key = _rkey(event.chat_id)
        if key in interval_30m_tasks:
            interval_30m_tasks[key].cancel()
        interval_30m_tasks[key] = asyncio.create_task(_say30_worker(key, event.chat_id, parts[1].strip()))
        await _smart_reply(event, "⏰ Har 30 minute baad message bhejne ka timer chalu ho gaya.")

    @ubot.on(events.NewMessage(pattern=r'^\.stop30$', outgoing=True))
    async def stop30_cmd(event):
        key = _rkey(event.chat_id)
        t = interval_30m_tasks.pop(key, None)
        if t:
            t.cancel()
            await _smart_reply(event, "🛑 30-minute timer band kar diya gaya.")
        else:
            await _smart_reply(event, "ℹ️ Is chat mein koi 30-minute timer nahi chal raha.")

    @ubot.on(events.NewMessage(pattern=r'^\.stop$', outgoing=True))
    async def stop_cmd(event):
        r_key = _rkey(event.chat_id)
        active_raids.discard(r_key)
        t = active_raid_tasks.pop(r_key, None)
        if t:
            t.cancel()
        for item in [x for x in rraid_targets if x[0] == owner_id and x[1] == event.chat_id]:
            rraid_targets.discard(item)
        for item in [x for x in echo_targets if x[0] == owner_id and x[1] == event.chat_id]:
            echo_targets.discard(item)
        chup_muted_users.clear()
        await _smart_reply(event, "🛑 Is chat ki active raid/echo/chup tasks rok di gayi hain.")

    @ubot.on(events.NewMessage(pattern=r'^\.stopall$', outgoing=True))
    async def stopall_cmd(event):
        for k in [x for x in active_raids if x[0] == owner_id]:
            active_raids.discard(k)
        for k in [x for x in active_raid_tasks if x[0] == owner_id]:
            t = active_raid_tasks.pop(k, None)
            if t:
                t.cancel()
        for item in [x for x in rraid_targets if x[0] == owner_id]:
            rraid_targets.discard(item)
        for item in [x for x in echo_targets if x[0] == owner_id]:
            echo_targets.discard(item)
        chup_muted_users.clear()
        await _smart_reply(event, "🛑 Sabhi active raids aur tasks rok diye gaye hain.")

    @ubot.on(events.NewMessage(pattern=r'^\.wipe$', outgoing=True))
    async def wipe_chat_cmd(event):
        r_key = _rkey(event.chat_id)
        active_raids.discard(r_key)
        t = active_raid_tasks.pop(r_key, None)
        if t:
            t.cancel()
        for item in [x for x in rraid_targets if x[0] == owner_id and x[1] == event.chat_id]:
            rraid_targets.discard(item)
        for item in [x for x in echo_targets if x[0] == owner_id and x[1] == event.chat_id]:
            echo_targets.discard(item)
        self_reacts.pop(r_key, None)
        user_react_targets.pop(r_key, None)
        all_reacts.pop(r_key, None)
        autopin_chats.discard(r_key)
        chup_muted_users.clear()
        await _smart_reply(event, "🧹 Chat wipe complete (raids, echo, reacts, autopin, chup reset).")

    @ubot.on(events.NewMessage(pattern=r'^\.clear$', outgoing=True))
    async def clear_cmd(event):
        await purge_handler(event)

    @ubot.on(events.NewMessage(pattern=r'^\.restart$', outgoing=True))
    async def restart_userbot_cmd(event):
        await _smart_reply(event, "🔄 Userbot session refresh ho raha hai...")
        try:
            await ubot.disconnect()
        except Exception:
            pass

    @ubot.on(events.NewMessage(pattern=r'^\.help$', outgoing=True))
    async def ubot_help_cmd(event):
        await _smart_reply(event, STATIC_COMMANDS_TEXT[:3950])

    # 12. FUN, TEXT, TTS & EXTRA UTILITIES (DM & GC MEIN SEEDHA BOLEGA)
    @ubot.on(events.NewMessage(pattern=r'^\.(history|nh)\b', outgoing=True))
    async def user_history_cmd(event):
        target = await _target_entity_from_event(event)
        if not target and event.is_private:
            try:
                target = await ubot.get_entity(event.chat_id)
            except Exception:
                target = None

        if not target:
            await _smart_reply(event, "ℹ️ Istemaal: Reply karein ya .history @username/id (ya .nh @username/id) likhein.")
            return

        await record_user_identity(target)
        uid_key = str(target.id)
        entry = user_history_store.get(uid_key, {})

        names = entry.get("names", [])
        usernames = entry.get("usernames", [])
        last_seen = entry.get("last_seen", "N/A")

        cur_name = _full_name_of(target)
        cur_uname = f"@{target.username}" if getattr(target, "username", None) else "None"

        name_lines = [f"  • {item['value']} ({item['at']})" for item in names[-8:]] or [f"  • {cur_name}"]
        uname_lines = [f"  • {item['value']} ({item['at']})" for item in usernames[-8:]] or [f"  • {cur_uname}"]

        text = (
            f"🕵️ Name & Username History\n"
            f"• User ID: {target.id}\n"
            f"• Current Name: {cur_name}\n"
            f"• Current Username: {cur_uname}\n"
            f"• Last Tracked: {last_seen}\n\n"
            f"📝 Names ({len(names)}):\n" + "\n".join(name_lines) + "\n\n"
            f"🔗 Usernames ({len(usernames)}):\n" + "\n".join(uname_lines)
        )
        await _smart_reply(event, text[:3950])

    @ubot.on(events.NewMessage(pattern=r'^\.roast$', outgoing=True))
    async def roast_cmd(event):
        txt = random.choice(ROAST_LINES)
        reply_to_id = None
        if event.is_reply:
            rep = await event.get_reply_message()
            reply_to_id = rep.id if rep else None
        await _chat_speak(event, f"🔥 {txt}", reply_to_id=reply_to_id)

    @ubot.on(events.NewMessage(pattern=r'^\.(iq|love|toss|dice|coin|rate)\b', outgoing=True))
    async def fun_misc_cmd(event):
        cmd = event.pattern_match.group(1)
        val = random.randint(1, 100)
        reply_to_id = None
        if event.is_reply:
            rep = await event.get_reply_message()
            reply_to_id = rep.id if rep else None
        if cmd == "iq":
            await _chat_speak(event, f"🧠 **IQ Score:** `{val}`", reply_to_id=reply_to_id)
        elif cmd == "love":
            await _chat_speak(event, f"💘 **Match Meter:** `{val}%`", reply_to_id=reply_to_id)
        elif cmd == "toss":
            await _chat_speak(event, f"🪙 **Toss:** `{random.choice(['Heads', 'Tails'])}`", reply_to_id=reply_to_id)
        elif cmd == "coin":
            await _chat_speak(event, f"🪙 **Coin:** `{random.choice(['Chit (Heads)', 'Pat (Tails)'])}`", reply_to_id=reply_to_id)
        elif cmd == "dice":
            await _chat_speak(event, f"🎲 **Dice:** `{random.randint(1, 6)}`", reply_to_id=reply_to_id)
        else:
            topic = event.raw_text.split(maxsplit=1)[1] if len(event.raw_text.split(maxsplit=1)) > 1 else "Yeh"
            await _chat_speak(event, f"⭐ **Rating for {topic}:** `{val}/100`", reply_to_id=reply_to_id)

    def _safe_calc(expr):
        cleaned = re.sub(r'[^0-9+\-*/().%\s]', '', expr)
        if not cleaned.strip():
            return None
        return eval(cleaned, {"__builtins__": None}, {})

    @ubot.on(events.NewMessage(pattern=r'^\.(calc|calc2)\b', outgoing=True))
    async def calc_cmd(event):
        parts = event.raw_text.split(maxsplit=1)
        if len(parts) < 2:
            await _chat_speak(event, "ℹ️ **Istemaal:** `.calc 25 * 4 + 10`")
            return
        try:
            res = _safe_calc(parts[1])
            await _chat_speak(event, f"🧮 **Result:** `{res}`")
        except Exception:
            await _chat_speak(event, "❌ **Galat math expression.**")

    @ubot.on(events.NewMessage(pattern=r'^\.(mock|mock2|reverse|clap|vapor|trim|caps|lower|title)\b', outgoing=True))
    async def text_transform_cmd(event):
        cmd = event.pattern_match.group(1)
        parts = event.raw_text.split(maxsplit=1)
        src = parts[1] if len(parts) > 1 else ""
        reply_to_id = None
        if event.is_reply:
            rep = await event.get_reply_message()
            reply_to_id = rep.id if rep else None
            if not src:
                src = (rep.raw_text or "") if rep else ""
        if not src:
            await _chat_speak(event, f"ℹ️ **Istemaal:** `.{cmd} [text]`")
            return

        if cmd in ("mock", "mock2"):
            out = "".join(c.upper() if i % 2 else c.lower() for i, c in enumerate(src))
        elif cmd == "reverse":
            out = src[::-1]
        elif cmd == "clap":
            out = " 👏 ".join(src.split())
        elif cmd == "vapor":
            out = " ".join(list(src.upper()))
        elif cmd == "trim":
            out = " ".join(src.split())
        elif cmd == "caps":
            out = src.upper()
        elif cmd == "lower":
            out = src.lower()
        else:
            out = src.title()
        await _chat_speak(event, out, reply_to_id=reply_to_id)

    @ubot.on(events.NewMessage(pattern=r'^\.(ship|slap|hug)$', outgoing=True))
    async def social_cmd(event):
        cmd = event.pattern_match.group(1)
        pct = random.randint(15, 100)
        reply_to_id = None
        if event.is_reply:
            rep = await event.get_reply_message()
            reply_to_id = rep.id if rep else None
        if cmd == "ship":
            await _chat_speak(event, f"💞 **Ship Compatibility:** `{pct}%`", reply_to_id=reply_to_id)
        elif cmd == "slap":
            await _chat_speak(event, "👋💥 **Slapped!**", reply_to_id=reply_to_id)
        else:
            await _chat_speak(event, "🤗 **Warm hug sent!**", reply_to_id=reply_to_id)

    @ubot.on(events.NewMessage(pattern=r'^\.(8ball|fact|shayari|tts)\b', outgoing=True))
    async def info_fun_cmd(event):
        cmd = event.pattern_match.group(1)
        reply_to_id = None
        rep_text = ""
        if event.is_reply:
            rep = await event.get_reply_message()
            reply_to_id = rep.id if rep else None
            rep_text = (rep.raw_text or "").strip() if rep else ""

        if cmd == "8ball":
            ans = random.choice(["Haan bilkul!", "Shayad.", "Abhi nahi.", "Pakka samjho."])
            await _chat_speak(event, f"🎱 **8Ball:** {ans}", reply_to_id=reply_to_id)
        elif cmd == "fact":
            await _chat_speak(event, "💡 **Fact:** Telegram MTProto fast encrypted messaging aur bots/userbots dono support karta hai.", reply_to_id=reply_to_id)
        elif cmd == "shayari":
            await _chat_speak(event, random.choice(SHAYARI_LINES_15), reply_to_id=reply_to_id)
        else:
            parts = event.raw_text.split(maxsplit=1)
            raw_arg = parts[1].strip() if len(parts) > 1 and parts[1].strip() else ""
            style_key = None
            txt = rep_text
            if raw_arg:
                first_tok = raw_arg.split()[0].lower()
                if first_tok in TTS_VOICE_STYLES:
                    style_key = first_tok
                    rest = raw_arg[len(raw_arg.split()[0]):].strip()
                    txt = rest or rep_text
                else:
                    txt = raw_arg

            if not txt:
                await _chat_speak(event, "ℹ️ **Istemaal:** `.tts [boy/bot/villen/demon/olddadaji/raidtts/syritts/cute/girl/robot/ghost] <text>`", reply_to_id=reply_to_id)
                return
            await _stealth_delete(event)
            if HAS_GTTS and gTTS is not None:
                mp3_path = None
                try:
                    tmp_mp3 = tempfile.NamedTemporaryFile(suffix=".mp3", delete=False)
                    tmp_mp3.close()
                    mp3_path = tmp_mp3.name
                    style_cfg = TTS_VOICE_STYLES.get(style_key or "", {})
                    lang_code = style_cfg.get("lang") or ("hi" if re.search(r'[\u0900-\u097F]', txt) else "en")
                    tld_code = style_cfg.get("tld", "com")
                    slow_flag = bool(style_cfg.get("slow", False))
                    tts_obj = gTTS(text=txt[:400], lang=lang_code, tld=tld_code, slow=slow_flag)
                    tts_obj.save(mp3_path)
                    mp3_path = _apply_tts_voice_style(mp3_path, style_key)
                    await ubot.send_file(event.chat_id, mp3_path, voice_note=True, reply_to=reply_to_id)
                    return
                except Exception:
                    pass
                finally:
                    if mp3_path and os.path.exists(mp3_path):
                        try:
                            os.remove(mp3_path)
                        except Exception:
                            pass
            try:
                prefix = f"[{style_key}] " if style_key else ""
                if reply_to_id:
                    await ubot.send_message(event.chat_id, f"🔊 {prefix}{txt}", reply_to=reply_to_id)
                else:
                    await ubot.send_message(event.chat_id, f"🔊 {prefix}{txt}")
            except Exception:
                pass

    @ubot.on(events.NewMessage(pattern=r'^\.steal$', outgoing=True))
    async def steal_media_cmd(event):
        if not event.is_reply:
            await _smart_reply(event, "ℹ️ Kisi media/photo/video message par reply karke .steal likhein.")
            return
        rep = await event.get_reply_message()
        if not rep or not rep.media:
            await _smart_reply(event, "❌ Replied message mein koi media nahi hai.")
            return
        tmp_path = None
        try:
            dl = await ubot.download_media(rep.media)
            if not dl:
                await _smart_reply(event, "❌ Media download nahi ho saka.")
                return
            tmp_path = dl if isinstance(dl, str) else None
            await ubot.send_file("me", dl, caption=rep.raw_text or "Stolen media")
            await _smart_reply(event, "📥 Media Saved Messages mein save ho gaya.")
        except Exception as e:
            await _smart_reply(event, f"❌ Steal fail: {e}")
        finally:
            if tmp_path and os.path.exists(tmp_path) and tmp_path.startswith("/tmp"):
                try:
                    os.remove(tmp_path)
                except Exception:
                    pass

    @ubot.on(events.NewMessage(pattern=r'^\.caption\b', outgoing=True))
    async def set_caption_cmd(event):
        if not event.is_reply:
            await _smart_reply(event, "ℹ️ Media message par reply karke .caption <text> likhein.")
            return
        rep = await event.get_reply_message()
        if not rep or not rep.media:
            await _smart_reply(event, "❌ Replied message mein koi media nahi hai.")
            return
        parts = event.raw_text.split(maxsplit=1)
        new_cap = parts[1].strip() if len(parts) > 1 and parts[1].strip() else ""
        try:
            await ubot.send_file(event.chat_id, rep.media, caption=new_cap)
        except Exception as e:
            await _smart_reply(event, f"❌ Caption send fail: {e}")

    @ubot.on(events.NewMessage(pattern=r'^\.ghost\b', outgoing=True))
    async def ghost_msg_cmd(event):
        parts = event.raw_text.split(maxsplit=2)
        delay = 5
        text = "👻 *Ghost message*"
        if len(parts) >= 2 and parts[1].isdigit():
            delay = max(1, min(int(parts[1]), 120))
            text = parts[2] if len(parts) > 2 else text
        elif len(parts) >= 2:
            text = " ".join(parts[1:])
        msg = await ubot.send_message(event.chat_id, text)
        await asyncio.sleep(delay)
        try:
            await msg.delete()
        except Exception:
            pass

    @ubot.on(events.NewMessage(pattern=r'^\.tginfo$', outgoing=True))
    async def tginfo_cmd(event):
        ent = await _target_entity_from_event(event)
        if not ent:
            ent = await ubot.get_entity(event.chat_id)
        eid = getattr(ent, "id", "N/A")
        uname = f"@{ent.username}" if getattr(ent, "username", None) else "None"
        title = getattr(ent, "title", None) or getattr(ent, "first_name", "Unknown")
        await _smart_reply(
            event,
            f"🪪 TG Info\n"
            f"• Name/Title: {title}\n"
            f"• ID: {eid}\n"
            f"• Username: {uname}"
        )

    @ubot.on(events.NewMessage(pattern=r'^\.bio\b', outgoing=True))
    async def set_bio_cmd(event):
        parts = event.raw_text.split(maxsplit=1)
        if len(parts) < 2:
            await _smart_reply(event, "ℹ️ Istemaal: .bio <apna bio>")
            return
        bio_txt = parts[1].strip()[:70]
        try:
            me = await ubot.get_me()
            await ubot(UpdateProfileRequest(
                first_name=getattr(me, "first_name", "") or "User",
                last_name=getattr(me, "last_name", "") or "",
                about=bio_txt
            ))
            await _smart_reply(event, f"📝 Bio update ho gayi: {bio_txt}")
        except Exception as e:
            await _smart_reply(event, f"❌ Bio fail: {e}")

    @ubot.on(events.NewMessage(pattern=r'^\.name\b', outgoing=True))
    async def set_name_cmd(event):
        parts = event.raw_text.split(maxsplit=1)
        if len(parts) < 2 or not parts[1].strip():
            await _smart_reply(event, "ℹ️ Istemaal: .name FirstName | LastName")
            return
        raw = parts[1].strip()
        if "|" in raw:
            f_name, l_name = [x.strip() for x in raw.split("|", 1)]
        else:
            f_name, l_name = raw, ""
        try:
            full_me = await ubot(GetFullUserRequest((await ubot.get_me()).id))
            cur_about = (getattr(getattr(full_me, "full_user", None), "about", "") or "")[:70]
            await ubot(UpdateProfileRequest(first_name=f_name, last_name=l_name, about=cur_about))
            await _smart_reply(event, f"✍️ Naam badal gaya: {f_name} {l_name}".strip())
        except Exception as e:
            await _smart_reply(event, f"❌ Name fail: {e}")

    # 13. PING, PING2, UPTIME, ALIVE, ID, INFO, WHOIS, CHATINFO, STATS, TIME, DATE, AFK, TIMEBIO, SAVE
    @ubot.on(events.NewMessage(pattern=r'^\.ping$', outgoing=True))
    async def ping_cmd(event):
        t0 = time.time()
        await ubot.get_me()
        ms = int((time.time() - t0) * 1000)
        await _smart_reply(event, f"🏓 Pong! {ms}ms | Uptime: {format_uptime()}")

    @ubot.on(events.NewMessage(pattern=r'^\.ping2$', outgoing=True))
    async def ping2_cmd(event):
        t0 = time.time()
        await ubot.get_me()
        ms = int((time.time() - t0) * 1000)
        await _smart_reply(event, f"⚡ Speed: {ms}ms • Uptime: {format_uptime()}")

    @ubot.on(events.NewMessage(pattern=r'^\.uptime$', outgoing=True))
    async def uptime_cmd(event):
        await _smart_reply(event, f"⏱️ Uptime: {format_uptime()}")

    @ubot.on(events.NewMessage(pattern=r'^\.(alive|alive2)$', outgoing=True))
    async def alive_cmd(event):
        me = await ubot.get_me()
        await _smart_reply(
            event,
            f"⚡ {BOT_BRAND} IS ALIVE!\n"
            f"• User: {getattr(me, 'first_name', 'User')} ({me.id})\n"
            f"• Owner: {OWNER_NAME}\n"
            f"• Uptime: {format_uptime()}"
        )

    @ubot.on(events.NewMessage(pattern=r'^\.(id|id2)$', outgoing=True))
    async def id_cmd(event):
        target_id = event.chat_id
        if event.is_reply:
            rep = await event.get_reply_message()
            target_id = rep.sender_id or event.chat_id
        await _smart_reply(event, f"🆔 ID: {target_id} | Chat ID: {event.chat_id}")

    @ubot.on(events.NewMessage(pattern=r'^\.(info|info2|whois|whois2)$', outgoing=True))
    async def whois_cmd(event):
        ent = await _target_entity_from_event(event)
        if not ent:
            ent = await ubot.get_me()
        await record_user_identity(ent)
        uname_str = f"@{ent.username}" if getattr(ent, "username", None) else "None"
        await _smart_reply(
            event,
            f"👤 User Info\n"
            f"• First Name: {getattr(ent, 'first_name', 'N/A')}\n"
            f"• Last Name: {getattr(ent, 'last_name', '') or ''}\n"
            f"• Username: {uname_str}\n"
            f"• ID: {getattr(ent, 'id', 'N/A')}"
        )

    @ubot.on(events.NewMessage(pattern=r'^\.(chatinfo|chatinfo2)$', outgoing=True))
    async def chatinfo_cmd(event):
        ent = await ubot.get_entity(event.chat_id)
        await _smart_reply(
            event,
            f"💬 Chat Info\n"
            f"• Title: {getattr(ent, 'title', getattr(ent, 'first_name', 'Chat'))}\n"
            f"• ID: {event.chat_id}"
        )

    @ubot.on(events.NewMessage(pattern=r'^\.(stats|stats2)$', outgoing=True))
    async def stats_cmd(event):
        await _smart_reply(
            event,
            f"📊 Stats\n"
            f"• Hosted Sessions: {len(user_sessions)}\n"
            f"• Active Raids: {len(active_raids)}\n"
            f"• RRAID Targets: {len(rraid_targets)}\n"
            f"• Echo Targets: {len(echo_targets)}\n"
            f"• Sudo Users: {len(sudo_users)}\n"
            f"• Tracked Users: {len(user_history_store)}\n"
            f"• Uptime: {format_uptime()}"
        )

    @ubot.on(events.NewMessage(pattern=r'^\.time$', outgoing=True))
    async def time_cmd(event):
        await _chat_speak(event, f"🕒 **Time:** `{datetime.now().strftime('%I:%M:%S %p')}`")

    @ubot.on(events.NewMessage(pattern=r'^\.date$', outgoing=True))
    async def date_cmd(event):
        await _chat_speak(event, f"📅 **Date:** `{datetime.now().strftime('%d %B %Y (%A)')}`")

    @ubot.on(events.NewMessage(pattern=r'^\.afk\b', outgoing=True))
    async def afk_cmd(event):
        parts = event.raw_text.split(maxsplit=1)
        reason = parts[1].strip() if len(parts) > 1 and parts[1].strip() else "Busy"
        afk_status[owner_id] = reason
        await _smart_reply(event, f"💤 AFK ON: {reason}")

    async def _timebio_loop():
        try:
            while True:
                now_str = datetime.now().strftime("%I:%M %p")
                bio_txt = f"🕒 {now_str} | {BOT_BRAND}"[:70]
                try:
                    me = await ubot.get_me()
                    await ubot(UpdateProfileRequest(
                        first_name=getattr(me, "first_name", "") or "User",
                        last_name=getattr(me, "last_name", "") or "",
                        about=bio_txt
                    ))
                except Exception:
                    pass
                await asyncio.sleep(60)
        except asyncio.CancelledError:
            pass

    @ubot.on(events.NewMessage(pattern=r'^\.timebio\s+(on|off)$', outgoing=True))
    async def timebio_cmd(event):
        mode = event.pattern_match.group(1).lower()
        existing = timebio_tasks.pop(owner_id, None)
        if existing:
            existing.cancel()
        if mode == "on":
            timebio_tasks[owner_id] = asyncio.create_task(_timebio_loop())
            await _smart_reply(event, "🕒 Live Time Bio ON.")
        else:
            await _smart_reply(event, "🛑 Live Time Bio OFF.")

    @ubot.on(events.NewMessage(pattern=r'^\.(save|save2)$', outgoing=True))
    async def save_msg_cmd(event):
        if not event.is_reply:
            await _smart_reply(event, "ℹ️ Kisi message par reply karke .save likhein.")
            return
        rep = await event.get_reply_message()
        try:
            await ubot.forward_messages("me", rep)
            await _smart_reply(event, "💾 Saved Messages mein forward kar diya gaya.")
        except Exception as e:
            await _smart_reply(event, f"❌ Save fail: {e}")

    # KEEP-ALIVE WATCHDOG (SESSION BEECH MEIN BAND HONE SE ROKNE KE LIYE)
    async def _keepalive_watchdog():
        try:
            while True:
                await asyncio.sleep(45)
                if not ubot.is_connected():
                    try:
                        await ubot.connect()
                    except Exception:
                        pass
                try:
                    await ubot.get_me()
                except Exception:
                    break
        except asyncio.CancelledError:
            pass

    await ubot.start()
    print(f"[Userbot Started] owner_id={owner_id}", flush=True)
    wd_task = asyncio.create_task(_keepalive_watchdog())
    try:
        await ubot.run_until_disconnected()
    finally:
        wd_task.cancel()


async def main():
    for uid_str, s_str in list(user_sessions.items()):
        try:
            uid_int = int(uid_str)
            launch_userbot_supervisor(s_str, uid_int)
        except Exception as e:
            print(f"Failed to resume session {uid_str}: {e}", flush=True)

    await bot.start(bot_token=BOT_TOKEN)
    print(f"=== {BOT_BRAND} IS LIVE ===", flush=True)
    await bot.run_until_disconnected()


if __name__ == "__main__":
    loop.run_until_complete(main())
