"""مولّد تلقائياً — مكتبة gpsoauth لـ APL.

مكتبة gpsoauth للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gpsoauth، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GPSOAUTH_FUNCS = {
    "جبسوث_SSL_كونتيكست": "gpsoauth.SSLContext",
    "جبسوث_SSL_كونتيكست_ضبط_البن_بروتوكولس": "gpsoauth.SSLContext.set_alpn_protocols",
    "جبسوث_إنشاء_سل_كونتيكست": "gpsoauth.create_ssl_context",
    "جبسوث_اوث_HTTP_ادابتير": "gpsoauth.AuthHTTPAdapter",
    "جبسوث_اوث_HTTP_ادابتير_ينيت_بولماناجير": "gpsoauth.AuthHTTPAdapter.init_poolmanager",
    "جبسوث_بويلد_اوث_هيديرس": "gpsoauth.build_auth_headers",
    "جبسوث_بويلد_ماستير_لوجين_بيانات": "gpsoauth.build_master_login_data",
    "جبسوث_بويلد_وث_بيانات": "gpsoauth.build_oauth_data",
    "جبسوث_بويلد_يكستشانج_توكين_بيانات": "gpsoauth.build_exchange_token_data",
    "جبسوث_بيرفورم_ماستير_لوجين": "gpsoauth.perform_master_login",
    "جبسوث_بيرفورم_وث": "gpsoauth.perform_oauth",
    "جبسوث_جوجل_بارس_اوث_ريسبونس": "gpsoauth.google.parse_auth_response",
    "جبسوث_جوجل_كونستروكت_سيجناتور": "gpsoauth.google.construct_signature",
    "جبسوث_جوجل_مفتاح_إلى_ستروكت": "gpsoauth.google.key_to_struct",
    "جبسوث_جوجل_مفتاح_فروم_ب_64": "gpsoauth.google.key_from_b64",
    "جبسوث_وتيل_بايتات_إلى_صحيح": "gpsoauth.util.bytes_to_int",
    "جبسوث_وتيل_صحيح_إلى_بايتات": "gpsoauth.util.int_to_bytes",
    "جبسوث_يكستشانج_توكين": "gpsoauth.exchange_token",
}

GPSOAUTH_CONSTS = {
    "جبسوث_AUTH_URL": "gpsoauth.AUTH_URL",
    "جبسوث_B64_KEY_7_3_29": "gpsoauth.B64_KEY_7_3_29",
    "جبسوث_USER_AGENT": "gpsoauth.USER_AGENT",
}

IMPORT_MODULES = ['gpsoauth', 'gpsoauth.google', 'gpsoauth.util']
IMPORT_CHECK = r"(?<![\w.])(?:gpsoauth)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GPSOAUTH_HELP = [
    "# gpsoauth - مكتبة gpsoauth للغة APL",
]

_GPSOAUTH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gpsoauth_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GPSOAUTH_CONSTS:
        return GPSOAUTH_CONSTS[word]
    if word in GPSOAUTH_FUNCS:
        return GPSOAUTH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GPSOAUTH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GPSOAUTH_TOKEN.sub(_gpsoauth_replace, text)
