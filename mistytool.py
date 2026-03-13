import websockets
import asyncio
import json
import time
import aiohttp
import random
import os
import re
import requests
import threading
import websocket
import ssl
import certifi
from datetime import datetime
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

os.system('cls' if os.name == 'nt' else 'clear')

with open('tokens.txt', 'r') as f:
    a = [b.strip() for b in f if b.strip()]

jdsfjk = []

c = {
    "name": "Spotify",
    "type": 2,
    "details": "https://discord.gg/FWJJCuTPue",
    "state": "MistLest Empire",
    "timestamps": {"start": int(time.time()), "end": int(time.time()) + 3600},
    "assets": {
        "large_image": "mp:stickers//1463258511868956799.png",
        "large_text": "MistLest Empire",
    },
    "party": {"id": "spotify:1234567890"},
    "flags": 48,
    "sync_id": "1S0ab1Xv89UqFWU0FJjRPs",
}

def d():
    print("                              ▄▄▄     ▄▄▄                       ▄▄▄▄▄▄▄           ▄▄ ")
    print("                               ███▄ ▄███            █▄         █▀▀██▀▀▀▀           ██")
    print("                               ██ ▀█▀ ██   ▀▀      ▄██▄           ██               ██")
    print("                               ██     ██   ██ ▄██▀█ ██ ██ ██      ██   ▄███▄ ▄███▄ ██")
    print("                               ██     ██   ██ ▀███▄ ██ ██▄██      ██   ██ ██ ██ ██ ██")
    print("                             ▀██▀     ▀██▄▄███▄▄██▀▄██▄▄▀██▀      ▀██▄▄▀███▀▄▀███▀▄██")
    print("                                                         ██                          ")
    print("                                                       ▀▀▀                           ")
    print("                                  ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾      ")
    print("                                     (1) status              (5) reaction            ")
    print("                                     (2) spamer              (6) token checker       ")
    print("                                     (3) verifier            (7) once sender         ")
    print("                                     (4) leaver              (8) scraper             ")
    print("                                                                                     ")

def e(ef):
    f = r"discord\.com/channels/(\d+)/(\d+)/(\d+)"
    g = re.search(f, ef)
    if g:
        return g.groups()
    return None, None, None

async def h():
    print("введи ссылку на сообщение с верификацией:")
    i = input('> ').strip()
    
    j, k, l = e(i)
    
    if not all([j, k, l]):
        print("неверная ссылка")
        input("нажми Enter чтобы продолжить...")
        return
    
    print("введи эмодзи для реакции:")
    n = input('> ').strip()
    await o(a, k, l, n)
    
    input("нажми Enter чтобы продолжить...")

async def o(r, s, t, u):
    v = []
    for w in r:
        v.append(x(w, s, t, u))
    await asyncio.gather(*v)

async def x(y, z, aa, ab):
    async with aiohttp.ClientSession() as ac:
        if ab.startswith('<:'):
            ad = ab.split(':')
            ae = ad[2].rstrip('>')
            af = ad[1]
            ag = f"{af}:{ae}"
        else:
            ag = ab
        
        url = f"https://discord.com/api/v10/channels/{z}/messages/{aa}/reactions/{ag}/@me"
        
        async with ac.put(url, headers={"Authorization": y}) as ai:
            aj = datetime.now().strftime("%H:%M:%S")
            
            if ai.status == 204:
                print(f'{aj} {y[:25]} токены верифицировались')
            elif ai.status == 429:
                ak = int(ai.headers.get("Retry-After", 1))
                print(f'{aj} {y[:25]} рейт лимиты {ak}с')
                await asyncio.sleep(ak)
            else:
                print(f'{aj} {y[:25]} ошибка {ai.status}')

async def fdsfas():
    print("введи ссылку на сообщение:")
    al = input('> ').strip()
    
    am, an, ao = e(al)
    
    if not all([am, an, ao]):
        print("неверная ссылка")
        input("нажми Enter чтобы продолжить...")
        return
    
    print("введи эмодзи для реакции:")
    ap = input('> ').strip()
    
    aq = []
    for ar in a:
        aq.append(as_(ar, an, ao, ap))
    
    await asyncio.gather(*aq)
    input("нажми Enter чтобы продолжить...")

async def as_(at, au, av, aw):
    async with aiohttp.ClientSession() as ax:
        if aw.startswith('<:'):
            ay = aw.split(':')
            az = ay[2].rstrip('>')
            ba = ay[1]
            bb = f"{ba}:{az}"
        else:
            bb = aw
        
        bc = f"https://discord.com/api/v10/channels/{au}/messages/{av}/reactions/{bb}/@me"
        
        async with ax.put(bc, headers={"Authorization": at}) as bd:
            be = datetime.now().strftime("%H:%M:%S")
            
            if bd.status == 204:
                print(f' {at[:25]} реакция поставлена')
            elif bd.status == 429:
                bf = int(bd.headers.get("Retry-After", 1))
                print(f'{at[:25]} рейт лимиты {bf}с')
                await asyncio.sleep(bf)
            else:
                print(f'{at[:25]} ошибка {bd.status}')

async def zxcvbnm():
    print("проверка токенов")
    print("")
    
    valid = 0
    invalid = 0
    
    for token in a:
        async with aiohttp.ClientSession() as session:
            async with session.get("https://discord.com/api/v10/users/@me", headers={"Authorization": token}) as resp:
                if resp.status == 200:
                    data = await resp.json()
                    username = data.get('username', 'unknown')
                    
                    print(f'{token[:25]} валид')
                    print(f'    пользователь {username}')
                    valid += 1
                elif resp.status == 401:
                    print(f'{token[:25]} невалидный токен')
                    invalid += 1
                elif resp.status == 429:
                    retry = int(resp.headers.get("Retry-After", 1))
                    print(f'{token[:25]} рейт лимит {retry}с')
                    await asyncio.sleep(retry)
                else:
                    print(f'{token[:25]} ошибка {resp.status}')
                    invalid += 1
    
    input("нажми Enter чтобы продолжить...")

async def jhgfdsa():
    print("введи id канала")
    qw = input('> ').strip()
    
    if not qw.isdigit():
        print("неверный id")
        input("нажми Enter чтобы продолжить...")
        return
    
    print("введи текст сообщения")
    er = input('> ').strip()
    
    print("введи задержку между отправками (секунды)")
    try:
        ty = float(input('> ').strip())
    except:
        ty = 1
    
    ui = []
    io = 0
    for op in a:
        ui.append(asdfgh(op, qw, er, io))
        io += ty
    
    await asyncio.gather(*ui)
    input("нажми Enter чтобы продолжить...")

async def asdfgh(token, channel, text, delay):
    await asyncio.sleep(delay)
    async with aiohttp.ClientSession() as session:
        url = f"https://discord.com/api/v10/channels/{channel}/messages"
        payload = {"content": text}
        async with session.post(url, headers={"Authorization": token}, json=payload) as resp:
            ts = datetime.now().strftime("%H:%M:%S")
            if resp.status == 200:
                print(f'{ts} {token[:25]} отправлено')
            elif resp.status == 429:
                retry = int(resp.headers.get("Retry-After", 1))
                print(f'{ts} {token[:25]} рейт лимит {retry}с')
            else:
                print(f'{ts} {token[:25]} ошибка {resp.status}')

async def ghjkl():
    print("введи id сервера")
    q = input('> ').strip()
    
    if not q.isdigit():
        print("неверный id")
        input("нажми Enter чтобы продолжить...")
        return
    
    print("введи id канала")
    w = input('> ').strip()
    
    if not w.isdigit():
        print("неверный id")
        input("нажми Enter чтобы продолжить...")
        return
    
    print("скрап запущен")
    
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    
    class Utils:
        @staticmethod
        def rangeCorrector(ranges):
            if [0, 99] not in ranges:
                ranges.insert(0, [0, 99])
            return ranges

        @staticmethod
        def getRanges(index, multiplier, memberCount):
            initialNum = int(index * multiplier)
            rangesList = [[initialNum, initialNum + 99]]
            if memberCount > initialNum + 99:
                rangesList.append([initialNum + 100, initialNum + 199])
            return Utils.rangeCorrector(rangesList)

        @staticmethod
        def parseGuildMemberListUpdate(response):
            memberdata = {
                "online_count": response["d"]["online_count"],
                "member_count": response["d"]["member_count"],
                "id": response["d"]["id"],
                "guild_id": response["d"]["guild_id"],
                "hoisted_roles": response["d"]["groups"],
                "types": [],
                "locations": [],
                "updates": []
            }
            for chunk in response['d']['ops']:
                memberdata['types'].append(chunk['op'])
                if chunk['op'] in ('SYNC', 'INVALIDATE'):
                    memberdata['locations'].append(chunk['range'])
                    if chunk['op'] == 'SYNC':
                        memberdata['updates'].append(chunk['items'])
                    else:
                        memberdata['updates'].append([])
                elif chunk['op'] in ('INSERT', 'UPDATE', 'DELETE'):
                    memberdata['locations'].append(chunk['index'])
                    if chunk['op'] == 'DELETE':
                        memberdata['updates'].append([])
                    else:
                        memberdata['updates'].append(chunk['item'])
            return memberdata

    class DiscordSocket(websocket.WebSocketApp):
        def __init__(self, token, guild_id, channel_id, all_tokens, existing_members=None):
            self.token = token
            self.guild_id = guild_id
            self.channel_id = channel_id
            self.all_tokens = all_tokens
            self.current_token_index = 0
            self.existing_members = existing_members or {}
            self.socket_headers = {
                "Accept-Encoding": "gzip, deflate, br",
                "Accept-Language": "en-US,en;q=0.9",
                "Cache-Control": "no-cache",
                "Pragma": "no-cache",
                "Sec-WebSocket-Extensions": "permessage-deflate; client_max_window_bits",
                "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_13_6) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/13.1.2 Safari/605.1.15"
            }
            super().__init__("wss://gateway.discord.gg/?encoding=json&v=9",
                             header=self.socket_headers,
                             on_open=self.sock_open,
                             on_message=self.sock_message,
                             on_close=self.sock_close,
                             on_error=self.sock_error)
            self.endScraping = False
            self.guilds = {}
            self.members = dict(existing_members)
            self.ranges = [[0, 0]]
            self.lastRange = 0
            self.packets_recv = 0
            self.connected = False
            self.ready = False
            self.last_update_time = time.time()
            self.scraping_complete = False
            self.no_data_count = 0
            self.should_try_next_token = False
            self.bot_count = 0
            self.total_seen = 0

        def run(self):
            self.run_forever(sslopt={"context": ssl_context})
            return self.members

        def get_next_token(self):
            if self.current_token_index >= len(self.all_tokens):
                return None
            token = self.all_tokens[self.current_token_index]
            self.current_token_index += 1
            return token

        def scrapeUsers(self):
            if not self.endScraping and self.ready:
                payload = {
                    "op": 14,
                    "d": {
                        "guild_id": self.guild_id,
                        "typing": True,
                        "activities": True,
                        "threads": True,
                        "channels": {
                            self.channel_id: self.ranges
                        }
                    }
                }
                self.send(json.dumps(payload))

        def sock_open(self, ws):
            self.connected = True
            current_token = self.all_tokens[0] if self.all_tokens else self.token
            auth_payload = {
                "op": 2,
                "d": {
                    "token": current_token,
                    "capabilities": 125,
                    "properties": {
                        "os": "Windows",
                        "browser": "Firefox",
                        "device": "",
                        "system_locale": "ru-RU",
                        "browser_user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:94.0) Gecko/20100101 Firefox/94.0",
                        "browser_version": "94.0",
                        "os_version": "10",
                        "referrer": "",
                        "referring_domain": "",
                        "referrer_current": "",
                        "referring_domain_current": "",
                        "release_channel": "stable",
                        "client_build_number": 103981,
                        "client_event_source": None
                    },
                    "presence": {
                        "status": "online",
                        "since": 0,
                        "activities": [],
                        "afk": False
                    },
                    "compress": False,
                    "client_state": {
                        "guild_hashes": {},
                        "highest_last_message_id": "0",
                        "read_state_version": 0,
                        "user_guild_settings_version": -1,
                        "user_settings_version": -1
                    }
                }
            }
            self.send(json.dumps(auth_payload))

        def heartbeatThread(self, interval):
            try:
                while self.connected and not self.endScraping:
                    self.send(json.dumps({"op": 1, "d": self.packets_recv}))
                    if self.ready and time.time() - self.last_update_time > 30:
                        if len(self.members) > 0:
                            self.endScraping = True
                            self.close()
                            break
                    time.sleep(interval)
            except Exception as e:
                return

        def sock_message(self, ws, message):
            try:
                decoded = json.loads(message)
            except:
                return
            if decoded is None:
                return
            if decoded["op"] != 11:
                self.packets_recv += 1
            if decoded["op"] == 10:
                threading.Thread(
                    target=self.heartbeatThread,
                    args=(decoded["d"]["heartbeat_interval"] / 1000,),
                    daemon=True
                ).start()
            if decoded["t"] == "READY":
                self.ready = True
                for guild in decoded["d"]["guilds"]:
                    self.guilds[guild["id"]] = {
                        "member_count": guild["member_count"],
                        "approximate_member_count": guild.get("approximate_member_count", guild["member_count"])
                    }
                if self.guild_id not in self.guilds:
                    self.endScraping = True
                    self.connected = False
                    self.close()
            if decoded["t"] == "READY_SUPPLEMENTAL":
                if self.guild_id in self.guilds:
                    member_count = self.guilds[self.guild_id]["member_count"]
                    self.ranges = Utils.getRanges(0, 100, member_count)
                    self.scrapeUsers()
                else:
                    self.endScraping = True
                    self.close()
            elif decoded["t"] == "GUILD_MEMBER_LIST_UPDATE":
                parsed = Utils.parseGuildMemberListUpdate(decoded)
                if parsed['guild_id'] == self.guild_id and ('SYNC' in parsed['types'] or 'UPDATE' in parsed['types']):
                    self.last_update_time = time.time()
                    for elem, index in enumerate(parsed["types"]):
                        if index == "SYNC":
                            update_size = len(parsed['updates'][elem]) if elem < len(parsed['updates']) else 0
                            if update_size == 0:
                                self.no_data_count += 1
                                if self.no_data_count >= 3 and len(self.members) > 0:
                                    member_count = self.guilds.get(self.guild_id, {}).get("member_count", 0)
                                    self.endScraping = True
                                    break
                                else:
                                    continue
                            else:
                                self.no_data_count = 0
                            for item in parsed["updates"][elem]:
                                if not isinstance(item, dict):
                                    continue
                                self.total_seen += 1
                                if "member" in item and "user" in item["member"]:
                                    mem = item["member"]
                                    if not isinstance(mem, dict) or not isinstance(mem.get("user"), dict):
                                        continue
                                    if mem["user"].get("bot", False):
                                        self.bot_count += 1
                                        continue
                                    if "embed" in mem:
                                        continue
                                    try:
                                        user_id = mem["user"]["id"]
                                        self.members[user_id] = {"id": user_id}
                                    except (KeyError, TypeError):
                                        continue
                        elif index == "UPDATE":
                            for item in parsed["updates"][elem]:
                                if not isinstance(item, dict):
                                    continue
                                self.total_seen += 1
                                if "member" in item and "user" in item["member"]:
                                    mem = item["member"]
                                    if not isinstance(mem, dict) or not isinstance(mem.get("user"), dict):
                                        continue
                                    if mem["user"].get("bot", False):
                                        self.bot_count += 1
                                        continue
                                    if "embed" in mem:
                                        continue
                                    try:
                                        user_id = mem["user"]["id"]
                                        self.members[user_id] = {"id": user_id}
                                    except (KeyError, TypeError):
                                        continue
                    if not self.endScraping:
                        self.lastRange += 1
                        if self.guild_id in self.guilds:
                            member_count = self.guilds[self.guild_id]["member_count"]
                            self.ranges = Utils.getRanges(self.lastRange, 100, member_count)
                            max_range = (member_count // 100 + 1) * 100
                            if self.lastRange * 100 >= max_range:
                                time.sleep(3)
                                self.scraping_complete = True
                                self.endScraping = True
                            else:
                                self.scrapeUsers()
                if self.endScraping:
                    self.close()

        def sock_error(self, ws, error):
            pass

        def sock_close(self, ws, close_code, close_msg):
            self.connected = False

    def test_token_in_guild(token, server_id):
        try:
            headers = {"Authorization": token}
            response = requests.get(f"https://discord.com/api/v9/users/@me/guilds", headers=headers, timeout=5, verify=False)
            if response.status_code == 200:
                guilds = response.json()
                for guild in guilds:
                    if guild.get("id") == server_id:
                        return True
            return False
        except:
            return False

    def read_tokens():
        if not os.path.exists("tokens.txt"):
            return []
        with open("tokens.txt", "r") as file:
            return [line.strip() for line in file.readlines() if line.strip()]

    valid_tokens = []
    tokens_list = read_tokens()

    for i, token in enumerate(tokens_list):
        if test_token_in_guild(token, q):
            valid_tokens.append(token)
    
    if not valid_tokens:
        print("нет токенов в сервере")
        input("нажми Enter чтобы продолжить...")
        return
    
    all_members = {}
    token = valid_tokens[0]
    try:
        sb = DiscordSocket(token, q, w, valid_tokens, all_members)
        members = sb.run()
        for user_id in members:
            if user_id not in all_members:
                all_members[user_id] = {"id": user_id}
    except Exception as e:
        print(f'ошибка {e}')
    
    if all_members:
        scrap_dir = "scrapes"
        if not os.path.exists(scrap_dir):
            os.makedirs(scrap_dir)
        
        filename = f"{scrap_dir}/scrap_{q}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, "w") as f:
            for user_id in all_members:
                f.write(f"<@{user_id}>\n")
        
        print(f"сохранено пингов {len(all_members)}")
    else:
        print("пользователи не найдены")
    
    input("нажми Enter чтобы продолжить...")

def ba():
    print("если оставить пустым будут настройки мистлеста")
    
    bb = c.copy()
    bb["assets"] = c["assets"].copy()
    
    bc = input("details ").strip()
    if bc:
        bb["details"] = bc
    
    bd = input("state ").strip()
    if bd:
        bb["state"] = bd
    
    be = input("large_text ").strip()
    if be:
        bb["assets"]["large_text"] = be
    
    bf = input("id стикера для large_image ").strip()
    if bf:
        if not bf.startswith("mp:stickers//"):
            bf = f"mp:stickers//{bf}"
        bb["assets"]["large_image"] = bf
    
    return bb

async def bg():
    print("1 спотифай")
    print("2 твич")
    bh = input('выбери тип статуса ').strip()
    
    if bh == "2":
        bi = {
            "name": "Twitch",
            "type": 1,
            "url": "https://www.twitch.tv/username",
            "details": "Streaming Just Chatting",
            "state": "MistLest Empire",
            "timestamps": {"start": int(time.time())},
            "assets": {
                "large_image": "twitch:287682"
            }
        }
        print("ссылка на твич")
        bj = input('> ')
        if bj:
            bi["url"] = bj
        print("название стрима")
        bk = input('> ')
        if bk:
            bi["details"] = bk
        bl = bi
    else:
        bl = ba()
    
    bm = [asyncio.create_task(bn(bo, bl)) for bo in a]
    await asyncio.gather(*bm)
    
    input("нажми Enter чтобы продолжить...")

async def bn(bp, bq):
    br = 0
    while True:
        try:
            async with websockets.connect('wss://gateway.discord.gg/?v=10&encoding=json', max_size=None) as bs:
                bt = None
                async for bu in bs:
                    bv = json.loads(bu)
                    if bv.get("op") == 10:
                        bw = bv["d"]["heartbeat_interval"] / 1000
                        bt = asyncio.create_task(bx(bw, bs))
                        by = {
                            "op": 2,
                            "d": {
                                "token": bp,
                                "properties": {
                                    "$os": "Linux",
                                    "$browser": "Chrome",
                                    "$device": ""
                                },
                                'compress': False
                            },
                        }
                        await bs.send(json.dumps(by))
                    elif bv.get("op") == 11:
                        pass
                    elif bv.get("t") == "READY":
                        await bs.send(json.dumps({'op': 3, 'd': {
                            'since': 0,
                            'activities': [bq],
                            'status': 'online',
                            'afk': False
                        }}))
                        print(f'{datetime.now().strftime("%Y-%m-%d %H:%M:%S")} статус установлен для {bp[:25]}')
                        
                        while True:
                            await asyncio.sleep(40)
                            try:
                                await bs.send(json.dumps({'op': 3, 'd': {
                                    'since': 0,
                                    'activities': [bq],
                                    'status': 'online',
                                    'afk': False
                                }}))
                            except:
                                break
        except:
            br += 1
            if br > 5:
                break
            await asyncio.sleep(5)
            continue

async def bz():
    global jdsfjk
    
    ca = input('использовать спотифай в сообщениях да/нет ').lower().strip() == 'да'
    
    cb = c
    if ca:
        cb = ba()
    
    while True:
        try:
            cc = float(input('задержка между сообщениями 0.5-3 сек ').strip())
            if 0.5 <= cc <= 3:
                break
            print("задержка должна быть от 0.5 до 3 секунд")
        except ValueError:
            print("введи число")
    
    server_id = input('id сервера ').strip()
    
    use_pings = False
    pings_count = 0
    
    if server_id.isdigit() and os.path.exists("scrapes"):
        scrap_files = [f for f in os.listdir("scrapes") if f.startswith(f"scrap_{server_id}") and f.endswith(".txt")]
        
        if scrap_files:
            latest_file = sorted(scrap_files)[-1]
            with open(f"scrapes/{latest_file}", "r") as f:
                jdsfjk = [line.strip() for line in f if line.strip()]
            print(f"найден скрап с {len(jdsfjk)} пингами")
            
            use_pings = input('использовать эти пинги да/нет ').lower().strip() == 'да'
            if use_pings:
                while True:
                    try:
                        pings_count = int(input('сколько пингов в сообщении 1-5 ').strip())
                        if 1 <= pings_count <= 5:
                            break
                        print("от 1 до 5")
                    except ValueError:
                        print("введи число")
    
    cd = input('текст спама ').strip()
    ce = input('id каналов через запятую ').strip()
    cf = [cg.strip() for cg in ce.split(',') if cg.strip()]
    
    await asyncio.gather(*(ch(ci, cd, cf, ca, cc, cb, use_pings, pings_count) for ci in a))
    
    input("нажми Enter чтобы продолжить...")

async def kl():
    print("введи id сервера или all для выхода со всех")
    km = input('> ').strip()
    
    kn = []
    for ko in a:
        kn.append(kp(ko, km))
    
    await asyncio.gather(*kn)
    print("токены вышли с сервера")
    input("нажми Enter чтобы продолжить...")

async def kp(kq, kr):
    async with aiohttp.ClientSession() as ks:
        if kr.lower() == 'all':
            async with ks.get("https://discord.com/api/v10/users/@me/guilds", headers={"Authorization": kq}) as kt:
                if kt.status == 200:
                    ku = await kt.json()
                    for kv in ku:
                        kw = kv['id']
                        async with ks.delete(f"https://discord.com/api/v10/users/@me/guilds/{kw}", headers={"Authorization": kq}) as kx:
                            ky = datetime.now().strftime("%H:%M:%S")
                            if kx.status == 204:
                                print(f'{ky} {kq[:25]} вышел с {kw}')
                            else:
                                print(f'{ky} {kq[:25]} ошибка {kx.status}')
                        await asyncio.sleep(1)
        else:
            async with ks.delete(f"https://discord.com/api/v10/users/@me/guilds/{kr}", headers={"Authorization": kq}) as kz:
                la = datetime.now().strftime("%H:%M:%S")
                if kz.status == 204:
                    print(f'{la} {kq[:25]} вышел с {kr}')
                else:
                    print(f'{la} {kq[:25]} ошибка {kz.status}')

async def cj():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        d()
        ck = input('выбери \n> ').strip()
        
        if ck == "1":
            await bg()
        elif ck == "2":
            await bz()
        elif ck == "3":
            await h()
        elif ck == "4":
            await kl()
        elif ck == "5":
            await fdsfas()
        elif ck == "6":
            await zxcvbnm()
        elif ck == "7":
            await jhgfdsa()
        elif ck == "8":
            await ghjkl()
        elif ck == "выход" or ck == "0":
            break
        else:
            continue

async def bx(cl, cm):
    while True:
        await asyncio.sleep(cl)
        try:
            cn = {"op": 1, "d": None}
            await cm.send(json.dumps(cn))
        except:
            break

async def co(cp, cq, cr, cs, ct, cu, cv, use_pings, pings_count):
    failed = False
    async with aiohttp.ClientSession() as cw:
        while not failed:
            try:
                cx = random.choice(cs)
                
                async with cw.get(f"https://discord.com/api/v10/channels/{cx}", headers={"Authorization": cq}) as check:
                    if check.status != 200:
                        print(f'{datetime.now().strftime("%Y-%m-%d %H:%M:%S")} {cq[:25]} нет доступа к каналу ошибка {check.status} остановка спама')
                        failed = True
                        break
                
                if use_pings and jdsfjk and len(jdsfjk) >= pings_count:
                    selected_pings = random.sample(jdsfjk, pings_count)
                    ping_text = ' '.join(selected_pings)
                    cy = f'{ping_text} {cr} ||{"".join(random.choices("qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM1234567890", k=5))}||'
                else:
                    cy = f'||{"".join(random.choices("qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM1234567890", k=5))}|| {cr} ||{"".join(random.choices("qwertyuiopasdfghjklzxcvbnmQWERTYUIOPASDFGHJKLZXCVBNM1234567890", k=5))}||'
                
                cz = {'content': cy}
                
                if ct:
                    cz["activity"] = {
                        'type': 3,
                        'session_id': cp,
                        'party_id': cv['party']['id']
                    }
                
                da = f"https://discord.com/api/v10/channels/{cx}/messages"
                
                async with cw.post(da, headers={"Authorization": cq}, json=cz) as db:
                    if db.status == 429:
                        dc = int(db.headers.get("Retry-After", 1))
                        print(f'{datetime.now().strftime("%Y-%m-%d %H:%M:%S")} {cq[:25]} рейт лимиты ожидание {dc} секунд')
                        await asyncio.sleep(dc)
                    elif db.status == 200:
                        dd = "с спотифай" if ct else "без спотифай"
                        ping_status = f"с {pings_count} пингами" if use_pings else "без пингов"
                        print(f'{datetime.now().strftime("%Y-%m-%d %H:%M:%S")} {cq[:25]} сообщение {cr[:10]} {dd} {ping_status}')
                        await asyncio.sleep(cu)
                    elif db.status in [401, 403, 404]:
                        print(f'{datetime.now().strftime("%Y-%m-%d %H:%M:%S")} {cq[:25]} критическая ошибка {db.status}, остановка')
                        failed = True
                        break
                    else:
                        print(f'{datetime.now().strftime("%Y-%m-%d %H:%M:%S")} {cq[:25]} ошибка {db.status}')
                        await asyncio.sleep(5)
            except:
                await asyncio.sleep(5)
                continue

async def ch(de, df, dg, dh, di, dj, use_pings, pings_count):
    failed = False
    while not failed:
        try:
            async with websockets.connect('wss://gateway.discord.gg/?v=10&encoding=json', max_size=None) as dk:
                async for dl in dk:
                    if failed:
                        break
                    dm = json.loads(dl)
                    if dm.get("op") == 10:
                        dn = dm["d"]["heartbeat_interval"] / 1000
                        asyncio.create_task(bx(dn, dk))
                        d_o = {
                            "op": 2,
                            "d": {
                                "token": de,
                                "properties": {
                                    "$os": "Linux",
                                    "$browser": "Chrome",
                                    "$device": ""
                                },
                                'compress': False
                            },
                        }
                        await dk.send(json.dumps(d_o))
                    if dm.get("t") == "READY":
                        dp = dm["d"]["session_id"]
                        
                        await dk.send(json.dumps({
                            'op': 3,
                            'd': {
                                'since': 0,
                                'activities': [dj],
                                'status': 'online',
                                'afk': True
                            }
                        }))
                        
                        asyncio.create_task(co(dp, de, df, dg, dh, di, dj, use_pings, pings_count))
                        
                        while True:
                            if failed:
                                break
                            await asyncio.sleep(40)
                            try:
                                await dk.send(json.dumps({
                                    'op': 3,
                                    'd': {
                                        'since': 0,
                                        'activities': [dj],
                                        'status': 'online',
                                        'afk': True
                                    }
                                }))
                            except:
                                break
        except:
            await asyncio.sleep(5)
            continue

if __name__ == "__main__":
    asyncio.run(cj())