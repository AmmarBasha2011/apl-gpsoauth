# مكتبة gpsoauth للغة APL

مكتبة gpsoauth للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `gpsoauth`.

## التثبيت

```
عمار مكتبة تحميل gpsoauth
```

أو من داخل مشروعك:

```apl
استورد gpsoauth
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `gpsoauth`، فلازم تكون متسطبة:

```
pip install gpsoauth
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 18، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جبسوث_SSL_كونتيكست` | `gpsoauth.SSLContext` | دالة |
| `جبسوث_SSL_كونتيكست_ضبط_البن_بروتوكولس` | `gpsoauth.SSLContext.set_alpn_protocols` | دالة |
| `جبسوث_إنشاء_سل_كونتيكست` | `gpsoauth.create_ssl_context` | دالة |
| `جبسوث_اوث_HTTP_ادابتير` | `gpsoauth.AuthHTTPAdapter` | دالة |
| `جبسوث_اوث_HTTP_ادابتير_ينيت_بولماناجير` | `gpsoauth.AuthHTTPAdapter.init_poolmanager` | دالة |
| `جبسوث_بويلد_اوث_هيديرس` | `gpsoauth.build_auth_headers` | دالة |
| `جبسوث_بويلد_ماستير_لوجين_بيانات` | `gpsoauth.build_master_login_data` | دالة |
| `جبسوث_بويلد_وث_بيانات` | `gpsoauth.build_oauth_data` | دالة |
| `جبسوث_بويلد_يكستشانج_توكين_بيانات` | `gpsoauth.build_exchange_token_data` | دالة |
| `جبسوث_بيرفورم_ماستير_لوجين` | `gpsoauth.perform_master_login` | دالة |
| `جبسوث_بيرفورم_وث` | `gpsoauth.perform_oauth` | دالة |
| `جبسوث_جوجل_بارس_اوث_ريسبونس` | `gpsoauth.google.parse_auth_response` | دالة |
| `جبسوث_جوجل_كونستروكت_سيجناتور` | `gpsoauth.google.construct_signature` | دالة |
| `جبسوث_جوجل_مفتاح_إلى_ستروكت` | `gpsoauth.google.key_to_struct` | دالة |
| `جبسوث_جوجل_مفتاح_فروم_ب_64` | `gpsoauth.google.key_from_b64` | دالة |
| `جبسوث_وتيل_بايتات_إلى_صحيح` | `gpsoauth.util.bytes_to_int` | دالة |
| `جبسوث_وتيل_صحيح_إلى_بايتات` | `gpsoauth.util.int_to_bytes` | دالة |
| `جبسوث_يكستشانج_توكين` | `gpsoauth.exchange_token` | دالة |
| `جبسوث_AUTH_URL` | `gpsoauth.AUTH_URL` | ثابت |
| `جبسوث_B64_KEY_7_3_29` | `gpsoauth.B64_KEY_7_3_29` | ثابت |
| `جبسوث_USER_AGENT` | `gpsoauth.USER_AGENT` | ثابت |
