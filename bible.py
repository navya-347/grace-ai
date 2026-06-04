import random

VERSES = {
    "sad": [
        {"verse": "Psalm 34:18", "text": "The Lord is close to the brokenhearted and saves those who are crushed in spirit."},
        {"verse": "Matthew 5:4", "text": "Blessed are those who mourn, for they will be comforted."},
        {"verse": "Psalm 147:3", "text": "He heals the brokenhearted and binds up their wounds."},
        {"verse": "2 Corinthians 1:3-4", "text": "God comforts us in all our troubles, so that we can comfort those in any trouble."},
        {"verse": "Psalm 30:5", "text": "Weeping may stay for the night, but rejoicing comes in the morning."},
    ],
    "hopeless": [
        {"verse": "Jeremiah 29:11", "text": "For I know the plans I have for you, plans to prosper you and not to harm you, plans to give you hope and a future."},
        {"verse": "Romans 15:13", "text": "May the God of hope fill you with all joy and peace as you trust in him."},
        {"verse": "Lamentations 3:22-23", "text": "His mercies never come to an end; they are new every morning; great is your faithfulness."},
        {"verse": "Isaiah 40:31", "text": "Those who hope in the Lord will renew their strength. They will soar on wings like eagles."},
        {"verse": "Psalm 42:11", "text": "Why, my soul, are you downcast? Put your hope in God, for I will yet praise him."},
    ],
    "anxious": [
        {"verse": "Philippians 4:6-7", "text": "Do not be anxious about anything, but in every situation, by prayer and petition, present your requests to God. And the peace of God will guard your hearts."},
        {"verse": "Matthew 11:28", "text": "Come to me, all you who are weary and burdened, and I will give you rest."},
        {"verse": "1 Peter 5:7", "text": "Cast all your anxiety on him because he cares for you."},
        {"verse": "Isaiah 41:10", "text": "Do not fear, for I am with you; do not be dismayed, for I am your God. I will strengthen you and help you."},
        {"verse": "John 14:27", "text": "Peace I leave with you; my peace I give you. Do not let your hearts be troubled and do not be afraid."},
    ],
    "angry": [
        {"verse": "Ephesians 4:26", "text": "In your anger do not sin. Do not let the sun go down while you are still angry."},
        {"verse": "Proverbs 15:1", "text": "A gentle answer turns away wrath, but a harsh word stirs up anger."},
        {"verse": "James 1:19-20", "text": "Everyone should be quick to listen, slow to speak and slow to become angry."},
        {"verse": "Psalm 37:8", "text": "Refrain from anger and turn from wrath; do not fret — it leads only to evil."},
    ],
    "lonely": [
        {"verse": "Deuteronomy 31:6", "text": "Be strong and courageous. The Lord your God goes with you; he will never leave you nor forsake you."},
        {"verse": "Psalm 23:4", "text": "Even though I walk through the darkest valley, I will fear no evil, for you are with me."},
        {"verse": "Hebrews 13:5", "text": "God has said, Never will I leave you; never will I forsake you."},
        {"verse": "Isaiah 43:4", "text": "You are precious and honored in my sight, and I love you."},
    ],
    "crisis": [
        {"verse": "Matthew 11:28", "text": "Come to me, all you who are weary and burdened, and I will give you rest."},
        {"verse": "Psalm 34:18", "text": "The Lord is close to the brokenhearted and saves those who are crushed in spirit."},
        {"verse": "Isaiah 43:2", "text": "When you pass through the waters, I will be with you. When you walk through the fire, you will not be burned."},
        {"verse": "Romans 8:38-39", "text": "Neither death nor life, neither angels nor demons, nothing in all creation, will be able to separate us from the love of God."},
    ],
    "happy": [
        {"verse": "Psalm 118:24", "text": "This is the day the Lord has made; let us rejoice and be glad in it."},
        {"verse": "Philippians 4:4", "text": "Rejoice in the Lord always. I will say it again: Rejoice!"},
        {"verse": "Nehemiah 8:10", "text": "The joy of the Lord is your strength."},
        {"verse": "Psalm 16:11", "text": "You make known to me the path of life; you will fill me with joy in your presence."},
    ],
    "grateful": [
        {"verse": "1 Thessalonians 5:18", "text": "Give thanks in all circumstances; for this is God's will for you in Christ Jesus."},
        {"verse": "Psalm 107:1", "text": "Give thanks to the Lord, for he is good; his love endures forever."},
        {"verse": "Colossians 3:17", "text": "Whatever you do, whether in word or deed, do it all in the name of the Lord Jesus, giving thanks to God."},
    ],
    "tired": [
        {"verse": "Matthew 11:28-29", "text": "Come to me, all you who are weary and burdened, and I will give you rest. Take my yoke upon you and learn from me."},
        {"verse": "Isaiah 40:29", "text": "He gives strength to the weary and increases the power of the weak."},
        {"verse": "Psalm 62:1", "text": "Truly my soul finds rest in God; my salvation comes from him."},
        {"verse": "Galatians 6:9", "text": "Let us not become weary in doing good, for at the proper time we will reap a harvest if we do not give up."},
    ],
    "lost": [
        {"verse": "Proverbs 3:5-6", "text": "Trust in the Lord with all your heart and lean not on your own understanding; in all your ways submit to him, and he will make your paths straight."},
        {"verse": "Psalm 119:105", "text": "Your word is a lamp for my feet, a light on my path."},
        {"verse": "Isaiah 30:21", "text": "Whether you turn to the right or to the left, your ears will hear a voice behind you, saying, This is the way; walk in it."},
    ]
}

CRISIS_KEYWORDS = [
    "end it", "kill myself", "want to die", "suicide", "no reason to live",
    "hurt myself", "self harm", "give up on life", "not worth living",
    "ending my life", "don't want to be here", "can't go on"
]

def get_verse(emotion: str) -> dict:
    verses = VERSES.get(emotion, VERSES["sad"])
    return random.choice(verses)

def is_crisis(text: str) -> bool:
    text_lower = text.lower()
    return any(keyword in text_lower for keyword in CRISIS_KEYWORDS)