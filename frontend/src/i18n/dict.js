/* ==========================================================================
   I18n lug'ati — uz / ru / en
   Tuzilma barcha tillarda bir xil. Kalit topilmasa — uz'ga tushadi.
   ========================================================================== */

import { extra } from './extra.js'
import { extra2 } from './extra2.js'
import { extra3 } from './extra3.js'
import { extra4 } from './extra4.js'
import { extra5 } from './extra5.js'

const uz = {
  nav: {
    last: 'Oxirgi:',
    enterCode: 'Kodni kiriting',
  },

  builder: {
    kicker: 'Onlayn taklifnoma yasovchi',
    titleA: "O'z taklifnomangizni",
    titleB: 'yarating',
    leadA:
      "Ma'lumotlarni kiriting, effekt va animatsiyalarni tanlang — natijani darhol jonli ko'ring. Tayyor bo'lgach,",
    leadStrong: 'maxfiy kod',
    leadB: ' olasiz.',

    sec1: "Tadbir ma'lumotlari",
    sec2: 'Qachon?',
    sec3: "Taklifnoma so'zlari",
    sec4: 'Dizayn temasi',
    sec5: 'Effekt va animatsiyalar',
    sec6: 'Shriftlar',
    fontSalute: 'Salomlashuv shrifti',
    fontNames: 'Ismlar shrifti',
    fontFrom: 'Kimdan shrifti',
    textFonts: 'Har bir matn shrifti',
    mineTitle: 'Mening taklifnomalarim',
    edit: 'Tahrirlash',
    open: 'Ochish',
    editNoKey:
      "Bu taklifnoma sizga tegishli emas yoki tahrirlash kaliti bu qurilmada yo‘q — uni faqat egasi (yoki yaratilgan qurilma) tahrirlay oladi.",
    saveBtn: "O'zgarishlarni saqlash",
    updatedTitle: 'Taklifnoma yangilandi',
    updatedSub: "O'zgarishlar saqlandi — havola va kod o'sha-o'sha.",
    editingNow: 'Tahrirlanmoqda',
    cancelEdit: 'Tahrirni bekor qilish',

    catLabel: "Bayram / tadbir turi — bosganingizda tayyor dizayn qo'llanadi",
    hintDefault: "O'z uslubingizni tanlang",
    presetApplied:
      '«{name}» uchun tayyor dizayn qo’llandi: tema, effektlar, animatsiyalar va matnlar. ',
    presetDate: 'Sana avtomatik to‘ldirildi. ',
    presetFree: 'Xohlagancha o‘zgartiring.',

    fName: 'Ism *',
    fNamePh: 'Masalan: Aziz',
    fNameErr: 'Ismni kiriting *',
    fLast: 'Familiya',
    fLastPh: 'Masalan: Karimov',
    fTo: 'Kimga — qabul qiluvchi',
    fToPh: "Barcha do'stlarimizga",
    fFrom: 'Kimdan — yuboruvchi',
    fFromPh: 'Aziz va Malika oilasidan',
    fPlace: 'Joy / manzil',
    fPlacePh: "Toshkent, Markaziy to'yxona",
    fDate: 'Sana *',
    fDateErr: 'Sanani tanlang *',
    fTime: 'Vaqt *',
    fTimeErr: 'Vaqt kiriting *',

    quickLbl: "Tez to'ldirish:",
    quickToday: 'Bugun',
    quickTomorrow: 'Ertaga',
    quickWeek: '+1 hafta',
    quickMonth: '+1 oy',

    timerA: 'Taymer ',
    timerB: 'kun, soat, daqiqa va soniya',
    timerC:
      " bo'yicha aniq hisoblanadi — mehmonlar tadbirgacha qolgan vaqtni soniyagacha ko'radi.",

    ambientLbl: 'Fon effektlari — bir nechtasini tanlang',
    particleLbl: 'Harakatli effektlar — cheklanmagan',
    count: '({n} ta)',
    textAnimLbl: 'Matn animatsiyasi — bitta',
    cardAnimLbl: 'Karta ochilish animatsiyasi — bitta',
    stdA: 'Standart animatsiyalar',
    stdB:
      " doim yoqilgan: yumshoq suzish, taymer nuri, yulduzcha titrashi va effektli fon. Effektlarni xohlagancha ko'paytiring — cheklov yo'q.",

    submit: 'Taklifnomani yasash',
    submitting: 'Yaratilmoqda...',
    err429: "Juda ko'p so'rov yuborildi — birozdan so'ng qayta urinib ko'ring.",
    errGeneric: 'Serverda xatolik yuz berdi. Qayta urinib ko‘ring.',
    footA: 'Yasagach, sizga',
    footStrong: 'maxfiy 8 belgili kod',
    footB: " va havola beriladi — uni faqat xohlagan odamingizga yuborasiz.",

    live: '● JONLI KO’RINISH',
    fullscreen: "To'liq ekran",
    prevNote: 'Har bir o‘zgarish shu yerda darhol aks etadi — taymer ham jonli ishlaydi.',
    close: '✕ Yopish',
    closeAria: 'Yopish',

    resTitle: 'Taklifnomangiz tayyor!',
    resSub: "Bu kodni faqat xohlagan odamlaringizga yuboring.",
    codeLbl: 'Taklifnoma kodi',
    copyLink: 'Linkni nusxalash',
    linkCopied: '✓ Nusxalandi',
    open: 'Taklifnomani ochish →',
    copyCode: 'Kodni nusxalash',
    codeCopied: '✓ Kod nusxalandi',
    newOne: '+ Yangi taklifnoma yasash',
    qrNote:
      "Hech kim noto'g'ri koddan sizning taklifnomangizni ko'ra olmaydi. Bir kodni istalgan son odam ko'ra oladi.",
    qrCap: 'QR kod — telefon kamerasi bilan oching',
    qrDl: '⬇ QR kodni yuklab olish',
    qrDlDone: '✓ Yuklab olindi',

    defTo: 'Kimga',
    defFrom: 'Kimdan',
    defName: 'Ism',
  },

  tc: {
    empty: "Hozircha matn yo'q — quyidagi tayyor matnlarni tanlang yoki o'zingiz yozing.",
    ph: "O'zingiz yozing... ({n}/{max})",
    add: "+ Qo'shish",
    defLabel: "Tayyor matnlar — bosing, qo'shiladi",
    allPicked: 'Barcha tayyor matnlar tanlandi',
    remove: "O'chirish",
  },

  enter: {
    title: 'Taklifnomani oching',
    leadA: 'Sizga berilgan ',
    leadStrong: '8 belgili kodni',
    leadB: " kiriting. Kodni faqat siz bilgan odamlar ko'ra oladi.",
    codeLbl: 'Taklifnoma kodi',
    caseNote: 'Koddagi harflar katta-kichikligi ahamiyatsiz',
    checking: 'Tekshirilmoqda...',
    submit: 'Taklifnomani ochish →',
    err404: 'Bunday kodli taklifnoma topilmadi. Kodni tekshirib qayta kiriting.',
    err429: "Juda ko'p urinish bo'ldi. Bir ozdan so'ng qayta urinib ko'ring.",
    errNet: "Serverga ulanib bo'lmadi.",
    badge1: 'Maxfiy',
    badge2: "Cheksiz ko'ruvchi",
    badge3: 'Aniq taymer',
    footQ: 'Taklifnoma yasashmoqchimisiz?',
    start: 'Boshlash →',
  },

  inv: {
    loading: 'Taklifnoma yuklanmoqda...',
    waking: "Server uyg'onmoqda — bir necha soniya olishi mumkin.",
    nfTitle: 'Taklifnoma topilmadi',
    nfCode: 'Kod',
    nfB: " bo'yicha taklifnoma mavjud emas. Kodni tekshiring yoki uni yasagan odamdan qayta so'rang.",
    enterNew: 'Yangi kod kirish →',
    create: 'Taklifnoma yasash',
    share: '↗ Ulashish',
    copied: '✓ Nusxalandi',
    codeBtn: 'Taklifnoma ✦ kod',
    toastCopied: 'Havola nusxalandi!',
    errNet: "Serverga ulanib bo'lmadi.",
    err429: "Juda ko'p urinish bo'ldi. Bir ozdan so'ng qayta urinib ko'ring.",
    errTimeout: 'Server javob bermadi. Internetni tekshirib, qayta urinib ko‘ring.',
    docTitle: '{name} — taklifnoma ✦ {code}',
    shareSuffix: 'taklifnoma',
    fsBtn: "To'liq ekran",
    coverHint: 'Taklifnomani ko‘rish uchun bosing',
    coverBtn: 'Konvertni ochish',
  },

  cd: {
    d: 'Kun',
    h: 'Soat',
    m: 'Daqiqa',
    s: 'Soniya',
    done: "Bayram muborak bo'lsin! ✦",
  },

  stage: {
    codeFoot: 'Kod · ',
    fallbackName: 'Taklifnoma',
  },

  holiday: {
    toy: "To'y",
    tugilgan_kun: "Tug'ilgan kun",
    oqituvchilar_kuni: "O'qituvchilar kuni",
    ramazon: 'Ramazon',
    eid_fitr: 'EID Bayrami',
    qurbon_hayit: 'Qurbon hayit',
    mustaqillik: 'Mustaqillik kuni',
    boshqa: 'Boshqa',
  },
  holidayHint: {
    toy: 'Klassik oltin uslub',
    tugilgan_kun: 'Quvonchli va yorqin',
    oqituvchilar_kuni: 'Har yili 1-oktabr',
    ramazon: 'Ro‘za oyi — sana tanlanadi',
    eid_fitr: 'Ro‘za hayiti',
    qurbon_hayit: 'Qurbon hayiti — sana tanlanadi',
    mustaqillik: 'Har yili 1-sentabr',
    boshqa: 'O‘z uslubingizni tanlang',
  },

  theme: {
    gold: 'Oltin kecha',
    rose: 'Atirgul',
    ocean: 'Moviy dengiz',
    violet: 'Binafsha tun',
    emerald: 'Zumrad',
    noir: 'Qora-oq',
  },
  ambient: {
    aurora: 'Aurora',
    waves: 'To‘lqinlar',
    spotlight: 'Projektor nuri',
    bokeh: 'Bokeh nuqtalar',
    rays: 'Aylanuvchi nurlar',
    smoke: 'Sirli tuman',
  },
  particle: {
    confetti: 'Konfetalar',
    hearts: 'Yurakchalar',
    snow: 'Qor g‘unchalari',
    stars: 'Yulduzlar',
    bubbles: 'Pufakchalar',
    petals: 'Atirgul barglari',
    fireworks: 'Havoyi olovlar',
    balloons: 'Uchuvchi sharlar',
    glitter: 'Tikranuvchi tufraq',
    rain: 'Romantik yomg‘ir',
  },
  textAnim: {
    fadeUp: 'Ixcham ko‘tarilish',
    typewriter: 'Chop etiluvchi',
    neon: 'Neon yonishi',
    glitch: 'Glitch',
    rainbow: 'Kamalak ranglar',
    bounce: 'Harflar sakraydi',
    flip: 'Aylanib ochiladi',
    blur: 'Xiralikdan tiniqlashuv',
  },
  cardAnim: {
    scaleIn: 'Kattalashib',
    slideUp: 'Pastdan ko‘tarilish',
    flipIn: 'RotateX ochilish',
    zoomBlur: 'Ravishdan',
    dropIn: 'Tushib kelib',
    elastic: 'Elastik',
  },

  defaultTexts: [
    'Hurmatli mehmonlar!',
    'Bizning baxtimizga quvonch qo‘shing!',
    'Keling, birga nishonlaymiz!',
    'Sizni kutamiz!',
    'Barcha yaqinlarimizni kutamiz!',
    'Unutilmas oqsham bo‘lsin!',
    'Hayotimizning eng shirali lahzasida bizni yolg‘iz qoldirmang.',
    'Quvonchli damlarda uchrashamiz!',
    'Meherbun yuraklar bilan kutamiz.',
    'Sizsiz bu bayram to‘liq bo‘lmaydi.',
    'Nafis dasturxonimizda biz bilan bo‘ling.',
    'Bir lahza baxt uchun — butun umr xotira uchun!',
  ],
  presetTexts: {
    toy: [
      'Hurmatli mehmonlar!',
      'Bizning baxtimizga quvonch qo‘shing!',
      'Keling, birga nishonlaymiz!',
    ],
    tugilgan_kun: [
      "Tug'ilgan kuningiz muborak bo'lsin!",
      "Sizga sog'lik, baxt va katta yutuqlar tilaymiz!",
      'Har kuningiz bayramga o‘xshasin!',
    ],
    oqituvchilar_kuni: [
      'Ustozlar kuni muborak bo‘lsin!',
      'Mehnatingiz samarali, sog‘ligingiz joyida bo‘lsin!',
      'Bilim bergan har bir so‘zingiz uchun rahmat!',
      'Siz bilan har doim faxrlanamiz.',
    ],
    ramazon: [
      'Ramazon oyi muborak bo‘lsin!',
      'Ro‘zangiz qabul, ibodatlaringiz muttasil bo‘lsin!',
      'Shu oyda yuraklaringiz tinch, dasturxonlaringiz barakali bo‘lsin.',
    ],
    eid_fitr: [
      'Ro‘za hayitingiz muborak bo‘lsin!',
      'Bayram kuningiz qutlug‘ va xayrli bo‘lsin!',
      'Qilingan ibodatlar qabul bo‘lsin!',
    ],
    qurbon_hayit: [
      'Qurbon hayitingiz muborak bo‘lsin!',
      'Qilingan qurbonlaringiz Alloh tomonidan qabul bo‘lsin!',
      'Bayramingiz xayrli, rizqingiz barakali bo‘lsin!',
    ],
    mustaqillik: ['Mustaqilligimiz muborak bo‘lsin!', 'Vatan tinch, xalq obod bo‘lsin!'],
    boshqa: ['Sizni kutamiz!', 'Quvonchli damlarda uchrashamiz!'],
  },
  presetTo: {
    toy: "Barcha do'stlarimizga",
    tugilgan_kun: 'Quvonchli tabriklaymiz!',
    oqituvchilar_kuni: 'Hurmatli o‘qituvchilarimizga',
    ramazon: 'Barcha musulmon birodarlarimizga',
    eid_fitr: 'Barcha yaqinlarimizga',
    qurbon_hayit: 'Barcha yaqinlarimizga',
    mustaqillik: 'Aziz vatandoshlar!',
    boshqa: 'Hurmatli mehmonlar!',
  },
  presetFrom: {
    toy: 'Bizdan',
    tugilgan_kun: 'Sizni sevuvchilar',
    oqituvchilar_kuni: 'Sizning shogirdlaringiz',
    ramazon: 'Sizdan hurmat bilan',
    eid_fitr: 'Hayit bilan tabriklab',
    qurbon_hayit: 'Hayit bilan',
    mustaqillik: 'Oila va do‘stlar',
    boshqa: 'Bizdan',
  },

  months: [
    'yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun',
    'iyul', 'avgust', 'sentabr', 'oktabr', 'noyabr', 'dekabr',
  ],
  weekdays: ['Yakshanba', 'Dushanba', 'Seshanba', 'Chorshanba', 'Payshanba', 'Juma', 'Shanaba'],
  yearSuffix: '-y',
}

/* ------------------------------------------------------------------ ru --- */
const ru = {
  nav: {
    last: 'Последний:',
    enterCode: 'Ввести код',
  },

  builder: {
    kicker: 'Онлайн-конструктор приглашений',
    titleA: 'Создайте своё',
    titleB: 'приглашение',
    leadA:
      'Заполните данные, выберите эффекты и анимации — увидите результат сразу. Когда всё готово, вы получите',
    leadStrong: 'секретный код',
    leadB: '.',

    sec1: 'Данные события',
    sec2: 'Когда?',
    sec3: 'Текст приглашения',
    sec4: 'Тема оформления',
    sec5: 'Эффекты и анимации',
    sec6: 'Шрифты',
    fontSalute: 'Шрифт приветствия',
    fontNames: 'Шрифт имён',
    fontFrom: 'Шрифт «от кого»',
    textFonts: 'Шрифт каждого текста',
    mineTitle: 'Мои приглашения',
    edit: 'Редактировать',
    open: 'Открыть',
    editNoKey:
      'Это приглашение не ваше или ключ редактирования отсутствует на устройстве — менять его может только владелец (или устройство, где оно создано).',
    saveBtn: 'Сохранить изменения',
    updatedTitle: 'Приглашение обновлено',
    updatedSub: 'Изменения сохранены — код и ссылка те же.',
    editingNow: 'Редактируется',
    cancelEdit: 'Отменить редактирование',

    catLabel: 'Праздник / тип события — при нажатии применяется готовый дизайн',
    hintDefault: 'Выберите свой стиль',
    presetApplied:
      'Для «{name}» применён готовый дизайн: тема, эффекты, анимации и тексты. ',
    presetDate: 'Дата заполнена автоматически. ',
    presetFree: 'Меняйте как угодно.',

    fName: 'Имя *',
    fNamePh: 'Например: Азиз',
    fNameErr: 'Введите имя *',
    fLast: 'Фамилия',
    fLastPh: 'Например: Каримов',
    fTo: 'Кому — получатель',
    fToPh: 'Всем нашим друзьям',
    fFrom: 'От кого — отправитель',
    fFromPh: 'От Азиза и Малики',
    fPlace: 'Место / адрес',
    fPlacePh: 'Ташкент, центральный танцевальный дом',
    fDate: 'Дата *',
    fDateErr: 'Выберите дату *',
    fTime: 'Время *',
    fTimeErr: 'Укажите время *',

    quickLbl: 'Быстрое заполнение:',
    quickToday: 'Сегодня',
    quickTomorrow: 'Завтра',
    quickWeek: '+1 неделя',
    quickMonth: '+1 месяц',

    timerA: 'Таймер ',
    timerB: 'дни, часы, минуты и секунды',
    timerC:
      ' — точно отсчитывает время; гости видят, сколько осталось до события, до секунды.',

    ambientLbl: 'Фоновые эффекты — можно несколько',
    particleLbl: 'Движущиеся эффекты — без ограничений',
    count: '({n})',
    textAnimLbl: 'Анимация текста — один вариант',
    cardAnimLbl: 'Анимация появления карточки — один вариант',
    stdA: 'Стандартные анимации',
    stdB:
      ' всегда включены: мягкое парение, луч таймера, мерцание звёзд и фон с эффектами. Добавляйте эффекты сколько угодно — без ограничений.',

    submit: 'Создать приглашение',
    submitting: 'Создаётся...',
    err429: 'Слишком много запросов — попробуйте чуть позже.',
    errGeneric: 'Ошибка сервера. Попробуйте ещё раз.',
    footA: 'После создания вы получите',
    footStrong: 'секретный 8-символьный код',
    footB: ' и ссылку — отправляйте только тем, кому захотите.',

    live: '● ЖИВОЙ ПРОСМОТР',
    fullscreen: 'Во весь экран',
    prevNote: 'Каждое изменение сразу отражается здесь — таймер тоже живой.',
    close: '✕ Закрыть',
    closeAria: 'Закрыть',

    resTitle: 'Ваше приглашение готово!',
    resSub: 'Отправляйте этот код только тем, кому хотите.',
    codeLbl: 'Код приглашения',
    copyLink: 'Копировать ссылку',
    linkCopied: '✓ Скопировано',
    open: 'Открыть приглашение →',
    copyCode: 'Копировать код',
    codeCopied: '✓ Код скопирован',
    newOne: '+ Создать новое приглашение',
    qrNote:
      'Никто не может открыть ваше приглашение по чужому коду. Один код может посмотреть сколько угодно людей.',
    qrCap: 'QR-код — откройте камерой телефона',
    qrDl: '⬇ Скачать QR-код',
    qrDlDone: '✓ Скачано',

    defTo: 'Кому',
    defFrom: 'От кого',
    defName: 'Имя',
  },

  tc: {
    empty: 'Пока нет текстов — выберите готовые ниже или напишите свои.',
    ph: 'Напишите своё... ({n}/{max})',
    add: '+ Добавить',
    defLabel: 'Готовые тексты — нажмите, чтобы добавить',
    allPicked: 'Все готовые тексты выбраны',
    remove: 'Удалить',
  },

  enter: {
    title: 'Откройте приглашение',
    leadA: 'Введите ',
    leadStrong: '8-символьный код',
    leadB: ', который вам дали. Увидеть приглашение могут только те, кто знает код.',
    codeLbl: 'Код приглашения',
    caseNote: 'Регистр букв в коде не важен',
    checking: 'Проверка...',
    submit: 'Открыть приглашение →',
    err404: 'Приглашение с таким кодом не найдено. Проверьте код и попробуйте снова.',
    err429: 'Слишком много попыток. Попробуйте чуть позже.',
    errNet: 'Не удалось подключиться к серверу.',
    badge1: 'Конфиденциально',
    badge2: 'Безлимит просмотров',
    badge3: 'Точный таймер',
    footQ: 'Хотите создать приглашение?',
    start: 'Начать →',
  },

  inv: {
    loading: 'Загрузка приглашения...',
    waking: 'Сервер просыпается — это может занять несколько секунд.',
    nfTitle: 'Приглашение не найдено',
    nfCode: 'Код',
    nfB:
      ' — такое приглашение не найдено. Проверьте код или попросите создателя прислать его заново.',
    enterNew: 'Ввести новый код →',
    create: 'Создать приглашение',
    share: '↗ Поделиться',
    copied: '✓ Скопировано',
    codeBtn: 'Приглашение ✦ код',
    toastCopied: 'Ссылка скопирована!',
    errNet: 'Не удалось подключиться к серверу.',
    err429: 'Слишком много попыток. Попробуйте чуть позже.',
    errTimeout: 'Сервер не ответил. Проверьте интернет и попробуйте снова.',
    docTitle: '{name} — приглашение ✦ {code}',
    shareSuffix: 'приглашение',
    fsBtn: 'Во весь экран',
    coverHint: 'Нажмите, чтобы увидеть приглашение',
    coverBtn: 'Открыть конверт',
  },

  cd: {
    d: 'Дни',
    h: 'Часы',
    m: 'Минуты',
    s: 'Секунды',
    done: 'С праздником! ✦',
  },

  stage: {
    codeFoot: 'Код · ',
    fallbackName: 'Приглашение',
  },

  holiday: {
    toy: 'Свадьба',
    tugilgan_kun: 'День рождения',
    oqituvchilar_kuni: 'День учителя',
    ramazon: 'Рамадан',
    eid_fitr: 'Ид аль-Фитр',
    qurbon_hayit: 'Курбан-байрам',
    mustaqillik: 'День независимости',
    boshqa: 'Другое',
  },
  holidayHint: {
    toy: 'Классический золотой стиль',
    tugilgan_kun: 'Яркий и радостный',
    oqituvchilar_kuni: 'Каждый год 1 октября',
    ramazon: 'Месяц поста — дата выбирается',
    eid_fitr: 'Праздник разговения',
    qurbon_hayit: 'Курбан-байрам — дата выбирается',
    mustaqillik: 'Каждый год 1 сентября',
    boshqa: 'Выберите свой стиль',
  },

  theme: {
    gold: 'Золотая ночь',
    rose: 'Роза',
    ocean: 'Морская волна',
    violet: 'Фиолетовая ночь',
    emerald: 'Изумруд',
    noir: 'Чёрно-белый',
  },
  ambient: {
    aurora: 'Аврора',
    waves: 'Волны',
    spotlight: 'Луч прожектора',
    bokeh: 'Точки боке',
    rays: 'Вращающиеся лучи',
    smoke: 'Туманный дым',
  },
  particle: {
    confetti: 'Конфетти',
    hearts: 'Сердечки',
    snow: 'Снежинки',
    stars: 'Звёзды',
    bubbles: 'Пузырьки',
    petals: 'Лепестки роз',
    fireworks: 'Фейерверки',
    balloons: 'Воздушные шары',
    glitter: 'Переливающаяся бахрома',
    rain: 'Романтический дождь',
  },
  textAnim: {
    fadeUp: 'Плавный подъём',
    typewriter: 'Печатается',
    neon: 'Неоновое свечение',
    glitch: 'Глитч',
    rainbow: 'Радуга',
    bounce: 'Прыгающие буквы',
    flip: 'Разворот',
    blur: 'Из размытия в резкость',
  },
  cardAnim: {
    scaleIn: 'Увеличение',
    slideUp: 'Подъём снизу',
    flipIn: 'Поворот по X',
    zoomBlur: 'Приближение с размытием',
    dropIn: 'Падение сверху',
    elastic: 'Эластичный',
  },

  defaultTexts: [
    'Уважаемые гости!',
    'Присоединяйтесь к нашей радости!',
    'Давайте отметим вместе!',
    'Мы вас ждём!',
    'Ждём всех наших близких!',
    'Пусть этот вечер будет незабываемым!',
    'Не оставьте нас одинокими в самый сладкий момент нашей жизни.',
    'Увидимся в радостные минуты!',
    'Ждём вас с открытым сердцем.',
    'Без вас этот праздник неполный.',
    'Будьте нашими гостями за накрытым столом.',
    'Мгновение счастья — целая жизнь воспоминаний!',
  ],
  presetTexts: {
    toy: [
      'Уважаемые гости!',
      'Присоединяйтесь к нашей радости!',
      'Давайте отметим вместе!',
    ],
    tugilgan_kun: [
      'С днём рождения!',
      'Желаем здоровья, счастья и больших побед!',
      'Пусть каждый день будет праздником!',
    ],
    oqituvchilar_kuni: [
      'С Днём учителя!',
      'Пусть труд будет плодотворным, а здоровье крепким!',
      'Спасибо за каждое мудрое слово!',
      'Мы всегда вами гордимся.',
    ],
    ramazon: [
      'С наступающим Рамаданом!',
      'Пусть пост и молитвы будут приняты!',
      'Пусть в этом месяце сердца будут спокойны, а столы — обильны!',
    ],
    eid_fitr: [
      'С праздником Ид аль-Фитр!',
      'Праздничный день да будет благословенным!',
      'Пусть все молитвы будут приняты!',
    ],
    qurbon_hayit: [
      'С Курбан-байрамом!',
      'Пусть ваши жертвы будут приняты Аллахом!',
      'Пусть праздник будет благим, а рацион — обильным!',
    ],
    mustaqillik: ['С Днём независимости!', 'Мирной Родины и благополучия народу!'],
    boshqa: ['Мы вас ждём!', 'Увидимся в радостные минуты!'],
  },
  presetTo: {
    toy: 'Всем нашим друзьям',
    tugilgan_kun: 'С днём рождения!',
    oqituvchilar_kuni: 'Уважаемым учителям',
    ramazon: 'Всем нашим мусульманским братьям',
    eid_fitr: 'Всем нашим близким',
    qurbon_hayit: 'Всем нашим близким',
    mustaqillik: 'Дорогие соотечественники!',
    boshqa: 'Уважаемые гости!',
  },
  presetFrom: {
    toy: 'От нас',
    tugilgan_kun: 'Все, кто вас любит',
    oqituvchilar_kuni: 'Ваши ученики',
    ramazon: 'С уважением',
    eid_fitr: 'С праздником Ид',
    qurbon_hayit: 'С Курбан-байрамом',
    mustaqillik: 'Семья и друзья',
    boshqa: 'От нас',
  },

  months: [
    'января', 'февраля', 'марта', 'апреля', 'мая', 'июня',
    'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря',
  ],
  weekdays: ['Воскресенье', 'Понедельник', 'Вторник', 'Среда', 'Четверг', 'Пятница', 'Суббота'],
  yearSuffix: ' г.',
}

/* ------------------------------------------------------------------ en --- */
const en = {
  nav: {
    last: 'Last:',
    enterCode: 'Enter code',
  },

  builder: {
    kicker: 'Online invitation builder',
    titleA: 'Create your',
    titleB: 'invitation',
    leadA:
      "Fill in the details, pick effects and animations — see the live result instantly. Once you're done you'll get a",
    leadStrong: 'secret code',
    leadB: '.',

    sec1: 'Event details',
    sec2: 'When?',
    sec3: 'Invitation text',
    sec4: 'Design theme',
    sec5: 'Effects & animations',
    sec6: 'Fonts',
    fontSalute: 'Greeting font',
    fontNames: 'Names font',
    fontFrom: 'Sender font',
    textFonts: 'Font for each text',
    mineTitle: 'My invitations',
    edit: 'Edit',
    open: 'Open',
    editNoKey:
      'This invitation is not yours, or its editing key is not on this device — only the owner (or the device it was created on) can edit it.',
    saveBtn: 'Save changes',
    updatedTitle: 'Invitation updated',
    updatedSub: 'Changes saved — the code and link stay the same.',
    editingNow: 'Editing',
    cancelEdit: 'Cancel editing',

    catLabel: 'Holiday / event type — clicking applies a ready-made design',
    hintDefault: 'Choose your own style',
    presetApplied:
      'A ready design for “{name}” has been applied: theme, effects, animations and texts. ',
    presetDate: 'The date was filled in automatically. ',
    presetFree: 'Change anything you like.',

    fName: 'Name *',
    fNamePh: 'e.g. Aziz',
    fNameErr: 'Enter a name *',
    fLast: 'Surname',
    fLastPh: 'e.g. Karimov',
    fTo: 'To — recipient',
    fToPh: 'To all our friends',
    fFrom: 'From — sender',
    fFromPh: 'From Aziz and Malika',
    fPlace: 'Place / address',
    fPlacePh: 'Tashkent, central wedding hall',
    fDate: 'Date *',
    fDateErr: 'Pick a date *',
    fTime: 'Time *',
    fTimeErr: 'Enter a time *',

    quickLbl: 'Quick fill:',
    quickToday: 'Today',
    quickTomorrow: 'Tomorrow',
    quickWeek: '+1 week',
    quickMonth: '+1 month',

    timerA: 'The timer ',
    timerB: 'counts days, hours, minutes and seconds',
    timerC: ' precisely — guests see the time left until the event, down to the second.',

    ambientLbl: 'Background effects — pick a few',
    particleLbl: 'Motion effects — unlimited',
    count: '({n})',
    textAnimLbl: 'Text animation — pick one',
    cardAnimLbl: 'Card reveal animation — pick one',
    stdA: 'Standard animations',
    stdB:
      ' are always on: soft float, timer beam, star shimmer and effect background. Add as many effects as you like — no limits.',

    submit: 'Create invitation',
    submitting: 'Creating...',
    err429: 'Too many requests — please try again in a moment.',
    errGeneric: 'Server error. Please try again.',
    footA: "Once it's done you'll get a",
    footStrong: 'secret 8-character code',
    footB: ' and a link — send them only to the people you choose.',

    live: '● LIVE PREVIEW',
    fullscreen: 'Fullscreen',
    prevNote: 'Every change appears here instantly — the timer is live too.',
    close: '✕ Close',
    closeAria: 'Close',

    resTitle: 'Your invitation is ready!',
    resSub: 'Send this code only to the people you choose.',
    codeLbl: 'Invitation code',
    copyLink: 'Copy link',
    linkCopied: '✓ Copied',
    open: 'Open invitation →',
    copyCode: 'Copy code',
    codeCopied: '✓ Code copied',
    newOne: '+ Create another invitation',
    qrNote:
      'Nobody can open your invitation with a wrong code. Any number of people can view it with the right one.',
    qrCap: 'QR code — open it with your phone camera',
    qrDl: '⬇ Download QR code',
    qrDlDone: '✓ Downloaded',

    defTo: 'To',
    defFrom: 'From',
    defName: 'Name',
  },

  tc: {
    empty: 'No texts yet — pick the ready-made ones below or write your own.',
    ph: 'Write your own... ({n}/{max})',
    add: '+ Add',
    defLabel: 'Ready-made texts — click to add',
    allPicked: 'All ready-made texts selected',
    remove: 'Remove',
  },

  enter: {
    title: 'Open the invitation',
    leadA: 'Enter the ',
    leadStrong: '8-character code',
    leadB: " you were given. Only people who know the code can see the invitation.",
    codeLbl: 'Invitation code',
    caseNote: "Letter case doesn't matter",
    checking: 'Checking...',
    submit: 'Open invitation →',
    err404: 'No invitation with this code. Check it and try again.',
    err429: 'Too many attempts. Try again shortly.',
    errNet: 'Could not reach the server.',
    badge1: 'Private',
    badge2: 'Unlimited viewers',
    badge3: 'Accurate timer',
    footQ: 'Want to create an invitation?',
    start: 'Start →',
  },

  inv: {
    loading: 'Loading invitation...',
    waking: 'The server is waking up — this can take a few seconds.',
    nfTitle: 'Invitation not found',
    nfCode: 'Code',
    nfB:
      ' has no invitation. Check the code or ask the sender for it again.',
    enterNew: 'Enter a new code →',
    create: 'Create invitation',
    share: '↗ Share',
    copied: '✓ Copied',
    codeBtn: 'Invitation ✦ code',
    toastCopied: 'Link copied!',
    errNet: 'Could not reach the server.',
    err429: 'Too many attempts. Please try again in a moment.',
    errTimeout: 'The server did not respond. Check your connection and try again.',
    docTitle: '{name} — invitation ✦ {code}',
    shareSuffix: 'invitation',
    fsBtn: 'Fullscreen',
    coverHint: 'Tap to see the invitation',
    coverBtn: 'Open the envelope',
  },

  cd: {
    d: 'Days',
    h: 'Hours',
    m: 'Minutes',
    s: 'Seconds',
    done: 'Happy celebration! ✦',
  },

  stage: {
    codeFoot: 'Code · ',
    fallbackName: 'Invitation',
  },

  holiday: {
    toy: 'Wedding',
    tugilgan_kun: 'Birthday',
    oqituvchilar_kuni: "Teachers' Day",
    ramazon: 'Ramadan',
    eid_fitr: 'Eid al-Fitr',
    qurbon_hayit: 'Eid al-Adha',
    mustaqillik: 'Independence Day',
    boshqa: 'Other',
  },
  holidayHint: {
    toy: 'Classic gold style',
    tugilgan_kun: 'Bright and joyful',
    oqituvchilar_kuni: 'Every year Oct 1',
    ramazon: 'Month of fasting — pick a date',
    eid_fitr: 'Festival of breaking the fast',
    qurbon_hayit: 'Eid al-Adha — pick a date',
    mustaqillik: 'Every year Sep 1',
    boshqa: 'Choose your own style',
  },

  theme: {
    gold: 'Golden night',
    rose: 'Rose',
    ocean: 'Ocean blue',
    violet: 'Violet night',
    emerald: 'Emerald',
    noir: 'Black & white',
  },
  ambient: {
    aurora: 'Aurora',
    waves: 'Waves',
    spotlight: 'Spotlight beam',
    bokeh: 'Bokeh dots',
    rays: 'Rotating rays',
    smoke: 'Mysterious fog',
  },
  particle: {
    confetti: 'Confetti',
    hearts: 'Hearts',
    snow: 'Snowflakes',
    stars: 'Stars',
    bubbles: 'Bubbles',
    petals: 'Rose petals',
    fireworks: 'Fireworks',
    balloons: 'Balloons',
    glitter: 'Sparkling glitter',
    rain: 'Romantic rain',
  },
  textAnim: {
    fadeUp: 'Smooth rise',
    typewriter: 'Typewriter',
    neon: 'Neon glow',
    glitch: 'Glitch',
    rainbow: 'Rainbow',
    bounce: 'Bouncing letters',
    flip: 'Flip in',
    blur: 'Blur to sharp',
  },
  cardAnim: {
    scaleIn: 'Zoom in',
    slideUp: 'Slide up',
    flipIn: 'RotateX',
    zoomBlur: 'Zoom blur',
    dropIn: 'Drop in',
    elastic: 'Elastic',
  },

  defaultTexts: [
    'Dear guests!',
    'Share our joy with us!',
    "Let's celebrate together!",
    'We look forward to seeing you!',
    'We welcome all our loved ones!',
    'May this evening be unforgettable!',
    'Do not leave us alone in the sweetest moment of our lives.',
    'See you on joyful occasions!',
    'We await you with warm hearts.',
    'This celebration is not complete without you.',
    'Join us at our elegant table.',
    'A moment of joy — a lifetime of memories!',
  ],
  presetTexts: {
    toy: ['Dear guests!', 'Share our joy with us!', "Let's celebrate together!"],
    tugilgan_kun: [
      'Happy birthday!',
      'Wishing you health, happiness and great achievements!',
      'May every day feel like a celebration!',
    ],
    oqituvchilar_kuni: [
      "Happy Teachers' Day!",
      'May your work be fruitful and your health strong!',
      'Thank you for every wise word!',
      'We are always proud of you.',
    ],
    ramazon: [
      'Blessed Ramadan!',
      'May your fasting and prayers be accepted!',
      'May hearts be at peace and tables abundant this month.',
    ],
    eid_fitr: [
      'Blessed Eid al-Fitr!',
      'May this festive day be blessed!',
      'May all your prayers be accepted!',
    ],
    qurbon_hayit: [
      'Blessed Eid al-Adha!',
      'May your sacrifices be accepted by Allah!',
      'May the festival be blessed and your provision abundant!',
    ],
    mustaqillik: ['Happy Independence Day!', 'Peace to our land and prosperity to our people!'],
    boshqa: ['We look forward to seeing you!', 'See you on joyful occasions!'],
  },
  presetTo: {
    toy: 'To all our friends',
    tugilgan_kun: 'Happy birthday!',
    oqituvchilar_kuni: 'To our dear teachers',
    ramazon: 'To all our Muslim brothers and sisters',
    eid_fitr: 'To all our loved ones',
    qurbon_hayit: 'To all our loved ones',
    mustaqillik: 'Dear compatriots!',
    boshqa: 'Dear guests!',
  },
  presetFrom: {
    toy: 'From us',
    tugilgan_kun: 'From those who love you',
    oqituvchilar_kuni: 'Your students',
    ramazon: 'With respect',
    eid_fitr: 'With Eid greetings',
    qurbon_hayit: 'With Eid al-Adha greetings',
    mustaqillik: 'Family and friends',
    boshqa: 'From us',
  },

  months: [
    'January', 'February', 'March', 'April', 'May', 'June',
    'July', 'August', 'September', 'October', 'November', 'December',
  ],
  weekdays: ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
  yearSuffix: ',',
}

/* Bosh sahifa / hisob / kirish tarjimalari alohida fayllarda.
   Ichma-ich obyektlar ham qo'shiladi (masalan profile.* hamma fayldan yig'iladi). */
function mergeDeep(base, ...parts) {
  const out = { ...base }
  for (const part of parts) {
    if (!part) continue
    for (const [key, value] of Object.entries(part)) {
      const prev = out[key]
      if (
        value &&
        typeof value === 'object' &&
        !Array.isArray(value) &&
        prev &&
        typeof prev === 'object' &&
        !Array.isArray(prev)
      ) {
        out[key] = mergeDeep(prev, value)
      } else {
        out[key] = value
      }
    }
  }
  return out
}

export const dict = {
  uz: mergeDeep(uz, extra.uz, extra2.uz, extra3.uz, extra4.uz, extra5.uz),
  ru: mergeDeep(ru, extra.ru, extra2.ru, extra3.ru, extra4.ru, extra5.ru),
  en: mergeDeep(en, extra.en, extra2.en, extra3.en, extra4.en, extra5.en),
}
export const LOCALES = ['uz', 'ru', 'en']
