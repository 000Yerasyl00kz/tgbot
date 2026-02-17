import asyncio
import random
from telethon import TelegramClient
from telethon.errors import PeerFloodError, FloodWaitError

# Вставь сюда свои данные
api_id = 30019814
api_hash = "9503f264c97da9327a14a38fb77062fa"

# Список пользователей
users = [
    "SerikBurlibaev", "m1kaazh", "Qalybai", "Merl1n0410",
    "Adiana_Dirmanova", "ad1let_099", "Olzhasmyrza_10", "Usenuly_m", "Berik473",
    "Aset_7777", "barboza2000", "Altynbek898", "Paruh34", "hskz01",
    "EAbdulmutlapov", "Zhamataev00", "Asylbek458", "Adik_90_90", "sekesha", "Bibka2466",
    "jrKiDD1", "DAUREN1984", "Baha_Borzz", "Darhan949494", "Liverpoolkz5",
    "shanazzarovv", "tolik030291", "TonyBalbo", "nurssqe", "Kairat1414",
    "Arzygulzaitova512", "tasymovvv", "Andrey_080989", "Ermek200011",
    "AbdukhofizNuraliyev", "magzhanbr", "Moldir0722", "OxqLNdz", "Sula7600", "imrnsq",
    "Fannyface", "IbraHasanov", "Alexandra080795", "Elmira0278", "Alisher4833",
    "baah04", "AliTemir01", "admdamdam", "Ro8919", "Aitbek0616", "rasim_abdulaev",
    "Baglan274", "Baurzhan080", "Sanat4930", "e1nur1", "Yandex_Dokument",
    "Karshonty_013", "Art10181", "G_staff", "Aisel1999", "didar447", "nurekegoyy",
    "Bayisov", "DarkDady69", "Saida497", "meirzhanbqtyrov", "Arman_Jaidakpaev",
    "Sayan484", "zhandos_ejje", "Kalievali02", "Elizar_Stas", "AsylbekulyN", "uiieokh",
    "Anuar_Sagynbek", "Trueiva", "Yevgeniya86", "ruslan1897", "Darrrrtttyy", "consil777",
    "Kurer002", "Dmitry1257", "alisheeeeer19", "Almaz398", "nnurlybek7", "tatyana4732",
    "lpronukov", "Sooogl1", "EldeScrolls", "Erkebulan29", "Dragon44golden", "Ablay388",
    "Leonid_777_N", "Abzal1189", "Timmy_Voice", "erik45773", "assanovaeu", "Altay9704",
    "nnnmmmry", "Dinas32", "ArchSaid", "Erlan397", "abayutebayev", "Kanat3470",
    "Cyrill525", "zhangeldy2006", "Arnur1122", "Baur286", "Zenur32363",
    "Helena_ksergeevna", "zeinep2020", "LitovchenkoLana",
    "INEXSYRA", "Al1k5", "Adilzhan82", "Maulen76", "Akx_alx", "PixelRoamer",
    "Solarisproject", "Kenshilik_Zhanatbek", "tsueshimaa", "Jandos_066", "erkanat_9911",
    "GulTok999", "rinatzhumakhan", "Zako1994k", "kemoxa", "Kayrat485", "Nurai217",
    "KenjhebekDinara", "Rashaev_07", "muravei_2", "Nurrkhat", "ZrnKZT", "BKDake",
    "Dusar474", "AibaekI", "DinaraSagynbaikyzy", "beksqwer", "Orden135", "Shaim46",
    "Aza472", "Bagzhol_7", "Arlan488", "Danyl488", "aigerim141089", "Roman5363",
    "ZDES_baxa", "bookiqies", "OSCAR_batken", "mukhamad9", "Ald1kDI", "Ttttttt0707",
    "rama4847", "tJPRonEfwQT", "dimoxaa", "hikaotire", "gazizgaz", "Zhassulanbolatov",
    "Merruu_00", "beket007", "Maxinurturgunova", "Zhanat19880712", "aliw0807",
    "Baurzhan29", "niyaz077", "sultanovv05", "aibarys2006", "Kokpat", "Baglan199725",
    "Didar4947", "Zarutskiy24", "kriyato", "Bey6it", "kzmusic2", "Sharifjan0",
    "aukenoovaaa", "GarikVeloRun", "hfjoppi", "BEKAAVV06", "Ziyoohon", "DJEBB10",
    "Zhoomka", "Nurikk85", "berykbol", "Qwerty21052002", "asan_0", "dosi_0",
    "NIKNIZ1408", "Shooohruhhh", "Raba223", "nurik1234589", "aktilek_9494", "Sssswwww25",
    "Doni4738", "Simba0lp174", "BERKUTBRK", "YoushimuraEto", "Ainaanji", "Banu9676",
    "sanzhik019", "Zhoffrya", "amantai2005", "Zxjxjfi", "Damirmay15", "londonn57",
    "Miko13166", "Khudaibergen", "zzUlanzz", "Xanshaym14", "Elaman0498", "Zh_Ane1_07",
    "Didarjjj", "Marines98", "Zhasu27", "MarkinSerik", "Aiishaa242", "Al_Qozha",
    "Ponponpromax", "Punk3766", "Fkfkfkfk000", "Dmitryshatun", "Igor247309",
    "Yekaterina2008", "bakytjan03", "Ernaz04", "Vanop87", "Saro2004ss", "Rasim_Ka",
    "ankufik", "scueec", "oxygennotincludedd", "Mirzakulov_08", "Maksmironov000",
    "alikhaan667", "Abylai505", "ainashigilikova", "Duka533", "Kantpanzer", "Adil78910",
    "ospanovvtalgat", "adika95", "jaxjdm", "shakhrookh11", "bibosun1234", "Asik_Tbo",
    "Ergeen", "KZ_777TTT07", "sunex120", "krv_vld1D", "abubakir_maulen", "CRWWLNG",
    "Daurenbekov0507", "Adilzhan9611", "Kymusbek", "Rashka1423", "Islam27825",
    "bekssultan_01", "Almas0928", "Dakebro001", "Maloy931", "UBR_06", "Erikjan01",
    "nurkul098", "fim0chka", "akim2200", "Niko_Lis24", "ElenaHajat", "Fatima5156",
    "Maestrozz96", "TalgatSaev", "Karlos_Keamer", "Aga448", "Aslan_Amalbek", "Den41kk27",
    "OLDest_demonn", "ovenuo", "erlan2008", "Mark20Naid", "AlexanderDVLis", "Aseke1254",
    "mist16", "Kzlzs", "Alibek558", "airkazakh", "Erbolatbro", "Nuke_kkk", "kamikoto_d",
    "Daulet_1234", "Zhangeldi_Otarov", "Romanzz03", "Zhorakul", "beka_ismailov",
    "Nikolaypodr", "Suhrab9302", "kobrakai_Hawk228", "bau2204", "Arm911002",
    "mukhammed_kurbanbaev", "fxakx", "Aza_0208", "Aray_1213", "Erdos011", "pros_to_v",
    "suzzuyam", "Nursultanski", "serik0312", "gnhjr", "Aiddddddddddddddddd", "Adik_O_O",
    "Azamat2605", "alibextaz", "s1gnalFT", "Maka23112", "xW1nchester", "XSLIMREAPER",
    "qwerty10025", "N_chill_guy", "KuanyshOtegenov", "An_Ss09", "kadir_kz_11", "Erasyl02_N",
    "Erke8130", "Fatima_Gazizova", "KadirovaShakuram", "timur8304", "Kuba_oo7",
    "SEMASAN1970", "ShamiLion", "IlyaMGKLM", "Leorunder"
]


# Текст сообщения
message = """Здравствуйте!

Сдаём в аренду электросамокаты, электровелосипеды и мопеды.
Техника в хорошем состоянии, подойдёт для работы, курьерства и личных поездок.

🛴 Электросамокат
— 3 000 тг / сутки
— 12 000 тг / неделя
— 35 000 тг / месяц

🚴 Электровелосипед
— 4 000 тг / сутки
— 18 000 тг / неделя
— 50 000 тг / месяц

🛵 Мопед / электроскутер
— 7 000 тг / сутки
— 25 000 тг / неделя
— 100 000 тг / месяц

Также есть шлемы и защитное снаряжение.

Доступна аренда на 1 день, неделю, месяц или год.
Для фиксации техники требуется бронь 50%, остальная сумма оплачивается при получении.

Если хотите забронировать — напишите срок аренды и модель, всё оформим быстро.
"""

async def main():
    async with TelegramClient("session", api_id, api_hash) as client:

        for user in users:
            try:
                await client.send_message(user, message)
                print(f"Отправлено: {user}")

                # случайная задержка 90–150 секунд для безопасной рассылки
                delay = random.randint(90, 150)
                await asyncio.sleep(delay)

            except FloodWaitError as e:
                print(f"FloodWait: ждём {e.seconds} секунд")
                await asyncio.sleep(e.seconds)

            except PeerFloodError:
                print("PeerFlood — Telegram ограничил отправку. Скрипт остановлен.")
                break

            except Exception as e:
                print(f"Ошибка для {user}: {e}")

# Запуск
asyncio.run(main())