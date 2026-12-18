# قلم‌ها

قلم‌ها همراه مخزن هستند تا ساخت PDF روی هر دستگاه یکسان باشد و به قلم نصب‌شدهٔ سیستم وابسته نباشد. مسیرشان در `preamble/fonts.tex` تنظیم شده است.

| خانواده | کاربرد در کتاب | مجوز | منبع |
|---|---|---|---|
| Vazirmatn (وزیرمتن) | متن فارسی و ارقام؛ فقط وزن‌های Regular و Bold استفاده می‌شوند (وزن‌های دیگر در پوشه هست ولی به کار نمی‌رود) | SIL OFL 1.1 ([OFL-Vazirmatn.txt](OFL-Vazirmatn.txt)) | [rastikerdar/vazirmatn](https://github.com/rastikerdar/vazirmatn) |
| Liberation Sans | متن لاتین (نام دستورها، عبارت‌های انگلیسی) | SIL OFL 1.1 ([LICENSE-Liberation.txt](LICENSE-Liberation.txt)) | [liberationfonts/liberation-fonts](https://github.com/liberationfonts/liberation-fonts) |
| Liberation Mono | کد و خروجی ترمینال (با مقیاس ۰٫۹۲) | SIL OFL 1.1 | همان منبع |
| Liberation Serif | در پوشه هست ولی در تنظیم فعلی به کار نمی‌رود | SIL OFL 1.1 | همان منبع |

مجوز این قلم‌ها مستقل از مجوز متن کتاب است (مجوز کتاب در [LICENSE](../LICENSE) آمده است). نام نویسندگان Liberation در [AUTHORS-Liberation.txt](AUTHORS-Liberation.txt) است.

برای جایگزینی یک قلم، نام فایل را در `preamble/fonts.tex` عوض کنید و `make check` را اجرا کنید تا وجود فایل بررسی شود.
