REGEX_CRIME = (
    r'\b('
    # Вбивства та пряме насильство
    r'kill\w*|murd\w*|slay\w*|slaughter\w*|massacr\w*|homicid\w*|manslaughter|'
    r'blood\w*|gore|gory|bleed\w*|stalk\w*|abus\w*|assault\w*|'
    # Типажі злочинців
    r'predator\w*|psycho\w*|sociopath\w*|serial\s*killer\w*|villain\w*|'
    r'perpetrator\w*|felon\w*|offender\w*|maniac\w*|culprit\w*|outlaw\w*'
    r')\b'
)
REGEX_CONDEMN = (
    r'\b('
    # Моральний осуд, огида та зневага
    r'disgust\w*|vile|creep\w*|sicken\w*|repulsiv\w*|toxic\w*|red\s*flag\w*|'
    r'despicabl\w*|loath\w*|appall\w*|heinous|unacceptabl\w*|deplorabl\w*|'
    # Оцінка жаху, злості та нелюдяності
    r'horrif\w*|horrendous|terribl\w*|awful|evil\w*|monster\w*|beast|'
    r'psychotic|depraved|inhuman\w*|cruel\w*|cold\s*blooded|'
    # Реалізм травми, страждання жертви
    r'tragic|tragedy|trauma\w*|traumatiz\w*|survivor\w*|casualt\w*|victim\s*blam\w*|'
    # Правовий, кримінальний та каральний фінал
    r'justic\w*|prison|jail|arrest\w*|guilt\w*|punish\w*|convict\w*|'
    r'sentenc\w*|behind\s*bars|prosecut\w*|inmate\w*'
    r')\b'
)
REGEX_ROMANCE = (
    r'\b('
    # Поклоніння персонажу, статус фаворита
    r'simp\w*|stan\w*|fictional\s*man|fictional\s*men|book\s*boyfriend\w*|'
    r'comfort\s*character\w*|cinnamon\s*roll|babygirl|my\s*man|'
    # Шиперинг, емоційне захоплення та потяг
    r'ship\w*|otp|endgame|slow\s*burn|butterflies|fangirl\w*|'
    r'swoon\w*|crush\w*|infatuat\w*|fell\s*for|fall\w*\s*for|'
    # --- ЕСТЕТИЗАЦІЯ ТА ХУДОЖНІЙ МАГНЕТИЗМ ---
    r'aesthetic\w*|charismat\w*|fascinat\w*|allur\w*|mesmeriz\w*|captivat\w*|'
    r'romanticiz\w*|glamoriz\w*|glamouris\w*|poetic\w*|gothic|'
    # --- ПСИХОЛОГІЧНЕ ВИТРАВЛЯННЯ / МОРАЛЬНЕ ВІДБІЛЮВАННЯ ---
    r'misunderstood|tragic\s*past|broken\s*soul|sympathet\w*|empathiz\w*|relatabl\w*|'
    r'redeem\w*|redemption|forgiv\w*|justifi\w*|excuse\w*'
    r')\b'
)

REGEX_EMPATHY = (
    r'\b('
    r'heartbreak\w*|grief|griev\w*|prayer\w*|devastat\w*|poor\s*family|'
    r'rest\s*in\s*peace|rip|condolence\w*|mourn\w*|sadness|tragic|'
    r'sympath\w*|empath\w*|victim\w*|survivor\w*'
    r')\b'
)

REGEX_COMMODIFICATION = (
    r'\b('
    r'binge\w*|episode\w*|season\w*|podcast\w*|host\w*|entertain\w*|'
    r'addictiv\w*|recommend\w*|recs|narrat\w*|watch\w*|show\w*|'
    r'docuseries|documentar\w*|series|audiobook\w*|spotify|netflix'
    r')\b'
)

REGEX_PERPETRATOR = (
    r'\b('
    r'killer\w*|murderer\w*|shooter\w*|attacker\w*|assailant\w*|'
    r'perpetrator\w*|suspect\w*|criminal\w*|offender\w*|serial\s*killer\w*|'
    r'psychopath\w*|sociopath\w*|abuser\w*|monster\w*|culprit\w*'
    r')\b'
)

REGEX_VICTIM = (
    r'\b('
    r'victim\w*|casualt\w*|deceased|survivor\w*|hostage\w*|'
    r'target\w*|prey|injured|slain|killed\s*person|innocent\w*'
    r')\b'
)

REGEX_MEDIA = (
    r'\b('
    r'podcast\w*|episode\w*|watch\w*|show\w*|series|docuseries|documentar\w*|'
    r'audiobook\w*|book\w*|novel\w*|listen\w*|read\w*|binge\w*|fan\w*|fandom\w*|'
    r'host\w*|narrat\w*|recommend\w*|recs|netflix|hbo|hulu|spotify|stream\w*|'
    r'youtube\w*|channel\w*|video\w*'
    r')\b'
)

REGEX_LEGAL = (
    r'\b('
    r'court\w*|trial\w*|police\w*|cop\w*|detective\w*|investigat\w*|fbi|sheriff\w*|'
    r'interrogat\w*|arrest\w*|law\w*|judge\w*|jury|juror\w*|prosecut\w*|attorney\w*|'
    r'lawyer\w*|plea|testif\w*|testimony|sentence\w*|verdict\w*|convict\w*|prison\w*|'
    r'jail\w*|parole|death\s*penalty|bail|evidence\w*|dna|forensic\w*|autopsy\w*|'
    r'alibi\w*|fingerprint\w*'
    r')\b'
)

REGEX_INTELLECT = (
    r'\b('
    r'genius\w*|smart\w*|mastermind\w*|charming|charismatic|intelligent|'
    r'cunning|fascinating|brilliant|calculating|manipulative|chillingly\s*smart|'
    r'handsome|captivating|antihero\w*|complex\s*mind|machiavellian'
    r')\b'
)

REGEX_DECONSTRUCT = (
    r'\b('
    r'coward\w*|pathetic|loser\w*|mediocre|clumsy|monster\w*|parasite\w*|'
    r'disgusting|sicko\w*|creep\w*|scum|repulsive|incompetent|fool\w*|'
    r'deranged|sad\s*little\s*man|narcissist\w*|evil\s*loser'
    r')\b'
)