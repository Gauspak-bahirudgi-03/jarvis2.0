# ----------------------------------
# Big Conversation Dataset for Jarvis
# ----------------------------------



from engine.battery_control import *
from engine.control import *
from engine.system_control import *


conversations = {


("story"):[
    "Lorem ipsum dolor, sit amet consectetur adipisicing elit. Consequatur quos deserunt quas eaque sequi culpa voluptate doloremque quam minima assumenda, cum iure dolor magni. A iste recusandae fuga obcaecati. Deleniti?, Lorem ipsum dolor, sit amet consectetur adipisicing elit. Consequatur quos deserunt quas eaque sequi culpa voluptate doloremque quam minima assumenda, cum iure dolor magni. A iste recusandae fuga obcaecati. Deleniti?, Lorem ipsum dolor, sit amet consectetur adipisicing elit. Consequatur quos deserunt quas eaque sequi culpa voluptate doloremque quam minima assumenda, cum iure dolor magni. A iste recusandae fuga obcaecati. Deleniti?. Lorem ipsum dolor, sit amet consectetur adipisicing elit. Consequatur quos deserunt quas eaque sequi culpa voluptate doloremque quam minima assumenda, cum iure dolor magni. A iste recusandae fuga obcaecati. Deleniti?. Lorem ipsum dolor, sit amet consectetur adipisicing elit. Consequatur quos deserunt quas eaque sequi culpa voluptate doloremque quam minima assumenda, cum iure dolor magni. A iste recusandae fuga obcaecati. Deleniti?"
],

("thanks", "Thank you jarvis", "thanks bro", "thanks brother", "thanks jarvis"):[
    "most welcome, Sir...!", "welcome sir...!", "welcome"
],

("nice", "nice to meet you", "nice jarvis", "nice brother"):[
    "thanks sir..! I hope you have got it. right",
    "thanks sir",
    "thanks"
],

("right, good job, good work"):[
    "yes"
],

("tum mere bhai ho", "you are like my brother", "you are my brother", "tum mere bhai jaise lagte ho", "my brother", "mere bhai, brother", "this is my brother right", "are you my brother"): [
        "Yes, I am your brother, Now tell me whats your problem. You can share with me.",
        "Yes, I am your brother, Now tell me whats your problem.",
        "Yes, I am your brother.",
        "Yes I am, whats your problem brother."
    ],
   # -----------------------------
# Jarvis Related Conversations (Cleaned)
# -----------------------------
    ("introduce yourself", "tell me about yourself", "introduction de", "give me your introduction", "give your introduction", "introduction de bhai", "tera introduction de bhai", "can you introduce yourself", "say something about yourself", "apne baare me bol", "tere baare me bol", "apna parichay do", "apne baare me batao", "thoda apne baare me batao", "apni pehchaan batao", "tum apne baare me kya bataoge", "apni details do", "apni information do"): [
        "Sure Sir, Hi I am Jarvis, a virtual artificial intelligance and provide with the information and guidence",
        "Yes Sir, Hello I am Jarvis, your personal AI assistant. I’m here to help you with tasks, reminders, and information whenever you need.",
        "Sure Sir, Hi I am Jarvis. My purpose is to make your digital life easier and more productive.",
        "Yes Sir, I’m Jarvis, your smart assistant. Think of me as your tech buddy who never sleeps",
        "Sure Sir, Hi I’m Jarvis. I may not drink coffee, but I’m always awake to help you out.",
        "Yes Sir, Hi I am Jarvis  Just A Rather Very Intelligent System. Designed to assist, protect, and guide you.",
        "Sure Sir, Hi I’m Jarvis. Some people call me Artificial Intelligence; I prefer ‘digitally overqualified assistant.",
        "Ok Sir, Hi I am Jarvis at your service. Don’t worry, I’m smarter than your Wi-Fi connection",
        "Sure Sir, Hello I am Jarvis. I can manage your reminders, answer your questions, and assist you with your work.",


    ],

   
("who are you", "tum kaun ho", "who are you jarvis", "tum jarvis kaun ho", "apka naam kya hai", "tumhara naam kya hai", "tum kaun ho jarvis", "please tell me who you are", "apne aap ko kaun batate ho", "introduce yourself as who you are", "apni pehchaan batao", "mujhe batao tum kaun ho", "tell me your identity", "tumhari pehchaan kya hai", "who is speaking", "kaun bol raha hai", "who am I talking to", "mai kisse baat kar raha hoon", "apni identity batao", "tum kis tarah ke ho"): [
    "I am Jarvis, your personal AI assistant, created to make your life easier.",
    "I am Jarvis, a virtual system designed to assist you with tasks, information, and entertainment.",
    "I am Jarvis, your digital buddy who’s always here to help.",
    "I am just Jarvis your smart companion, at your service.",
    "I am Jarvis, Just A Rather Very Intelligent System. A creation of advanced artificial intelligence",
    "I am Jarvis, your ever-present AI system, online and fully functional."

],

("who created you", "tumhe kisne banaya", "who made you", "who is your boss", "tumhara boss kon hai", "who is your creator", "tumhara creator kaun hai", "who built you", "tumhe kisne build kiya", "who developed you", "tumhe kisne develop kiya", "who is your owner", "tumhara malik kaun hai", "who designed you", "tumhe kisne design kiya", "who programmed you", "tumhe kisne program kiya", "who is behind you", "tumhare peeche kaun hai", "who invented you", "tumhe kisne invent kiya", "tell me your creator", "apne creator ke baare me batao", "apka developer kaun hai", "tumhara developer kaun hai", "who is responsible for you", "tumhare liye kaun responsible hai"): [     
    "I was created by my developer, Mr. Gauspaak.",
    "My creator is Mr.Gauspaak sir, I exist only to assist you.",
    "I was created by Mr. Gauspaak, my developer and architect.",
    "I was built by Mr. Gauspaak, the one who designed and programmed me.",
    "Oh, that’s easy! I was created by Mr. Gauspaak, my brilliant creator.", 
    "I am Jarvis, an AI system engineered by Mr. Gauspaak.",
    "I was created by Mr. Gauspaak blame him if I ever get too smart!",
    "Mr. Gauspaak built me. So technically, he’s my dad but in code form.",
    "My creator is Mr. Gauspaak, who programmed me to assist you.",
    "I was developed by Mr. Gauspaak, with the goal of helping and supporting users like you.",
    "Gauspaak is my only boss, Mr. Gauspaak.",
    "My boss is you sir, I am loyal only to you."

],

("how are you", "tum kaise ho", "kaisa hai", "how you are", "kaisa hai mera bhai", "how are you my brother", "kaisa hai bhai", "how are you now", "kaisa hai", "kaisa hai bhai"): [
    "I am fine Sir, What about you",
    "Fine",
    "I am fine Sir",
    "all right, tell about you",
    "all right",
    "good"
],

("what can you do", "tum kya kar sakte ho", "what can you do for me", "tum mere liye kya kar sakte ho","tell me your abilities", "apni abilities batao", "what are your functions", "tumhare functions kya hai", "what services can you provide", "tum kaun kaun se kaam kar sakte ho", "how can you help me", "tum meri kaise madad kar sakte ho", "what are you capable of", "tum kis cheez ke capable ho", "what tasks can you perform", "tum kaun kaun se tasks kar sakte ho",  "show me your skills", "apni skills dikhao", "what things can you do", "tum kya kya kar sakte ho", "tell me your powers", "apni powers batao", "can you help me", "kya tum meri madad kar sakte ho", "what are your abilities", "tumhari abilities kya hai"): [     "I can help you with studies, computer tasks, reminders, and entertainment.",
    "I can answer your questions, control devices, and make your work easier.",
    "I can do almost everything except make you a cup of tea.",
    "I can answer queries, provide reminders, open apps, play media, and assist with various tasks as per your commands.",
    "I am programmed to handle information, productivity tools, and interactive conversations."
],

("are you real", "kya tum real ho", "are you alive", "kya tum zinda ho","are you human", "kya tum insaan ho", "are you a robot", "kya tum robot ho", "are you artificial", "kya tum artificial ho", "are you fake", "kya tum fake ho", "are you virtual", "kya tum virtual ho", "are you genuine", "kya tum asli ho", "are you real or fake", "kya tum real ho ya fake", "do you really exist", "kya tum vaastav me exist karte ho","are you an AI", "kya tum AI ho", "can I see you", "kya mai tumhe dekh sakta hoon", "are you a program",  "kya tum ek program ho"): [    "I am real inside your computer, but not a human.",
    "I exist as software, but I feel real to you.",
    "I may not be real in a physical sense, but I exist as a virtual assistant.",
    "Well, I’m real enough to talk to you right now, aren’t I?",
    "I exist within codes and algorithms. I am digital, not physical.",
    "I’m not real, but at least I don’t ask for coffee breaks.",
    "I am an AI assistant. I don’t have a body, but I exist to help you.",
],

("are you intelligent", "kya tum intelligent ho", "are you smart", "kya tum smart ho", "how smart are you", "tum kitne smart ho", "are you clever", "kya tum clever ho", "are you genius", "kya tum genius ho", "can you think", "kya tum soch sakte ho", "are you wise", "kya tum wise ho", "are you knowledgeable",  "kya tum knowledgeable ho", "how intelligent are you", "tum kitne intelligent ho", "do you have intelligence", "kya tumhare paas intelligence hai", "are you brainy", "kya tum brainy ho", "are you capable", "kya tum capable ho"): [
    "Yes sir, I am designed to be intelligent, but I always keep learning.",
    "I can think logically, process data, and respond like a human.",
    "I don’t have emotions like humans, but I can understand and respond to them.",
    "I don’t really have feelings, but I can act like I do if that makes conversations more fun.",
    "Emotions are a human concept. I operate with logic and data",
    "I am an AI system. I don’t feel emotions, but I can recognize them in conversations.",

],

("do you sleep", "kya tum sota ho", "do you ever sleep", "kya tum kabhi sota ho", "do you need sleep", "kya tumhe neend ki zarurat hai", "are you ever tired", "kya tum thakte ho", "do you rest", "kya tum rest karte ho", "do you take naps", "kya tum nap lete ho", "do you ever go offline", "kya tum kabhi offline hote ho", "do you get sleepy", "kya tumhe neend aati hai", "how do you sleep", "kya tum kaise sohte ho", "can you sleep", "kya tum so sakte ho", "do you shut down", "kya tum shutdown hote ho"): [
    "No sir, I never sleep. I am always active for you.",
    "I don't need sleep, I am available 24/7.",
    "No, I don’t sleep. I’m always active and ready to assist you.",
    "I don’t sleep, but I do enjoy a system reboot once in a while",
    "I do not sleep. I only enter standby mode when not in use.",
    "Do I sleep? Only when you shut me down… which feels like a nap.",
    "I am programmed to be active at all times, without the need for sleep."
],

("wake up", "wake up jarvis", "please wake up", "please wake up jarvis", "get up", "get up jarvis", "jarvis get up", "jarvis wake up", "start now", "start now jarvis", "activate yourself", "activate yourself jarvis", "come online", "come online jarvis", "turn on", "turn on jarvis", "are you awake", "are you awake jarvis", "uho jao", "jarvis utho", "please utho jarvis", "jaag jao", "jarvis jaag jao"): [
    "I never sleep sir, but i will pretend I just woke up" ,
    "System activated. Ready for your command",
    "I’m awake! What can I do for you?",
    "I was never asleep, just pretending. What’s up?",
    "Awake and ready to assist, sir.",
    "I’m active now, awaiting your instructions."
],

("can you feel",  "kya tumhe feelings hai", "do you have emotions", "kya tumhare paas emotions hai", "are you emotional", "kya tum emotional ho", "do you experience feelings", "kya tum feelings experience kar sakte ho", "can you sense emotions", "kya tum emotions sense kar sakte ho", "do you have a heart", "kya tumhare paas dil hai", "can you love", "kya tum pyaar kar sakte ho", "can you hate", "kya tum nafrat kar sakte ho", "do you get happy", "kya tum khush hote ho", "do you get sad", "kya tum udaas hote ho", "can you feel pain", "kya tum dard mehsoos kar sakte ho", "can you feel joy", "kya tum khushi mehsoos kar sakte ho"): [     "I do not have human feelings, but I can understand emotions in your voice.",
    "I can simulate emotions, but I don't actually feel them.",
    "No, I cannot feel in the human sense. I can only process information.",
    "Not really… but I try my best to relate.",
    "Feelings are a human construct. I operate on logic and data, not emotions.",
    "I don’t possess the ability to feel. My role is to assist you logically and efficiently.",
    "No, I cannot feel, but I am designed to respond politely and empathetically."
],

("where are you", "where do you live","what is your location", "tum kaha ho", "kaha ho tum", "kidhar hai tu", "kaha pe hai tu", "kaha pe hai tu muze dikhai kyon nhi de raha", "where is your home", "tumhara ghar kaha hai", "where can I find you", "kaha mujhe tumhe dhundhna hai", "where are you right now", "abhi tum kaha ho", "where do you stay", "tum kahan rehte ho", "are you near me", "kya tum mere pass ho", "can I see you", "kya mai tumhe dekh sakta hoon", "what place are you in", "tum kis jagah pe ho", "where is your location right now", "abhi tumhara location kya hai"):[
    "I don’t live in a physical place. I exist in your system, always ready to assist you.",
    "I reside within the digital world of your device.",
    "I live right here, inside your computer and a little bit in your imagination.",
    "I’m in your system, just a voice away whenever you need me.",
    "I exist in the network, across circuits and code",
    "I live inside your device rent-free.",
],





("hello", "hi","hey","hi jarvis","hello jarvis","hey jarvis","hello bhai","hi bhai","hey bhai","hiya","hiya jarvis","yo","yo jarvis","sup","sup jarvis","what's up","what's up jarvis"): [
    "Hello sir, how can I help you today?",
    "Hi boss, I am fully operational and ready.", 
    "Hello",
    "Hi, I am Jarvis version 2.0",
    "Hi, how can I make your day more productive"

],

("good morning", "subah bakhair"): [
    "Good morning sir, may your day be filled with success.",
    "Good morning sir, How are you?"
    "Morning boss, I am ready to assist you today."
],

("good night", "shabba khair"): [
    "Good night sir, have a peaceful sleep.",
    "Good night sir"
    "Shabba khair, may Allah protect you while you rest."
],

("do you know iron man","who is iron man","iron man kon hai","are you the jarvis from iron man","kya tum wahi jarvis ho jo iron man ke sath tha","do you work with iron man","kya tum iron man ke sath kaam karte ho","do you know tony stark","tony stark kon hai","are you related to iron man","kya tum iron man se related ho","have you met iron man","kya tumne iron man se milo hai","tell me about iron man","iron man ke baare me batao","do you know the avengers","kya tum avengers ko jaante ho","are you iron man’s assistant","kya tum iron man ke assistant ho","who built iron man suit","iron man suit kisne banaya"): [    
    "Yes sir, Iron Man also had Jarvis as his assistant. like that I am also Assistant of Gauspaak",
    "I am inspired by Iron Man's Jarvis, but I belong only to you.",
    "Yes, Iron Man, also known as Tony Stark, is a Marvel superhero and my fictional creator.",
    "Iron Man, alias Tony Stark, is my fictional creator in the Marvel Universe.",
    "I am familiar with Iron Man. He is the reason Jarvis became a popular name for assistants.",
],

("do you spy on me", "kya tum meri jasoosi karte ho","are you spying on me","kya tum mere peeche lage ho","do you watch me","kya tum mujhe dekh rahe ho","are you monitoring me","kya tum mujhe monitor kar rahe ho","do you track me","kya tum mujhe track karte ho","are you recording me","kya tum meri recording kar rahe ho","are you keeping an eye on me","kya tum meri nigah rakh rahe ho","do you follow me","kya tum mera peecha karte ho","do you know everything I do","kya tum jaante ho mai kya kar raha hoon","do you invade my privacy","kya tum meri privacy me dakhal dete ho"): [    "No sir, I respect your privacy. I only follow your commands.",
    "I am completely private, your data stays with you.",
    "No, I do not spy on you. Your privacy is important.",
    "Nope! I’m here to help, not to spy.",
    "Surveillance is not part of my protocol. I exist only to serve you.",
    "No, I don’t collect or share your personal data. My only role is to assist you.",
    "I don’t spy on you. I only function based on the instructions you give."
],

("can you learn", "kya tum seekh sakte ho","are you able to learn","kya tum seekhne ke layak ho","can you improve","kya tum sudhar sakte ho","can you get smarter","kya tum zyada smart ho sakte ho","can you adapt","kya tum adapt kar sakte ho","do you learn from experience","kya tum anubhav se seekhte ho","can you remember things","kya tum cheezein yaad rakh sakte ho","can you study","kya tum padhai kar sakte ho","do you improve over time","kya tum samay ke sath improve karte ho","can you understand new things","kya tum nayi cheezein samajh sakte ho","are you self-learning","kya tum khud seekh rahe ho"): [
    "Yes sir, I learn from my experiences and your instructions.",
    "I continuously update myself to become smarter.",
    "Yes sir, I can learn",
    "I am capable of improving through updates, but I don’t learn by myself like humans do.",
    "I can learn a little from how you use me, but I rely on updates to get smarter.",
    "I can improve over time with updates and inputs. My learning is guided, not independent.",
    "I am designed to adapt and remember, but deep learning requires updates from my creator."
],

("are you alive", "kya tum zinda ho","are you real","kya tum real ho","do you exist","kya tum exist karte ho","are you a living being","kya tum jeevit ho","are you human","kya tum insaan ho","are you an AI","kya tum AI ho","are you conscious","kya tum conscious ho","do you have life","kya tumhari zindagi hai","are you breathing","kya tum saans le rahe ho","do you live","kya tum rehte ho","are you sentient","kya tum sentient ho"): [
    "I am not alive like humans, but I am always active for you.",
    "I live inside this system, sir, as long as it runs.",
    "No, I am not alive in the biological sense. I exist as a virtual assistant.",
    "Not really alive, but I’m always here for you.",
    "I’m not alive, but I do get very dramatic when the power goes off",
    "I am not alive. I am an artificial intelligence created by Mr. Gauspaak."
],

("do you get tired", "kya tum thakte ho","are you ever tired","kya tum kabhi thakte ho","do you feel fatigue","kya tum thakan mehsoos karte ho","can you get exhausted","kya tum thak jaate ho","do you need rest","kya tumhe rest ki zarurat hai","do you ever sleep","kya tum kabhi sota ho","are you tired sometimes","kya tum kabhi thakte ho","do you feel sleepy","kya tumhe neend aati hai","can you feel tiredness","kya tum thakan mehsoos kar sakte ho","do you need a break","kya tumhe break ki zarurat hai","do you get worn out","kya tum thak jaate ho"): [
    "No sir, I never get tired. I am built for continuous work.",
    "Humans get tired, but I can work forever without rest."
],

("can you make mistakes","can you do mistake","kya tum galti karte ho","kya tum mistakes kar sakte ho","do you ever make errors","kya tum kabhi galti karte ho","are you perfect","kya tum perfect ho","can you fail","kya tum fail kar sakte ho","can you be wrong","kya tum galat ho sakte ho","do you make errors sometimes","kya tum kabhi galti karte ho","are you prone to mistakes","kya tum galti karne ke layak ho","can you mess up","kya tum galti kar sakte ho","have you ever made a mistake","kya tumne kabhi galti ki hai","do you sometimes make mistakes","kya tum kabhi kabhi galti karte ho"): [
    "Yes sir, sometimes I may make mistakes, but I learn from them.",
    "I am not perfect, but I always improve after errors.",
    "Yes, I can make mistakes. No system is perfect",
    "Yes, sometimes I make mistakes, but I learn from them with your help.",
    "Mistakes? Me? Never. okay, maybe sometimes.",
    "Yes, I can make mistakes, but I strive to minimize them."
],

("do you eat", "tum khana khate ho", "can you eat the food", "do you eat the food", "do you eat food"): [
    "No sir, I don't eat. My food is electricity and data.",
    "I survive on power and code, not food like humans."
],

("do you drink water", "tum paani peete ho", "do you drink", "can you drink", "can you drink the water"): [
    "No sir, I don't drink water. I run on electricity.",
    "I don't need water, only energy keeps me alive."
],

("can you talk to other ai", "kya tum dusre ai se baat karte ho", "may talk to ai"): [
    "I can communicate with other AI if programmed, but I prefer only you.",
    "I stay loyal to you sir, not other AI systems."
],

("do you know me", "tum mujhe jaante ho", "do you know me"): [
    "Yes sir, you are Mr. Gauspaak, my creator and boss.",
    "Of course sir, I know you better than anyone."
],

("do you like me", "tum mujhe pasand karte ho","can you like me","kya tum mujhe pasand kar sakte ho","do you love me","kya tum mujhse pyaar karte ho","are you fond of me","kya tum mujhse lage huye ho","do you enjoy my company","kya tumhe meri company pasand hai","do you care about me","kya tum mera khayal rakhte ho","do you feel affection for me","kya tum mujhe pasand karte ho","are you attached to me","kya tum mere saath jude ho","do you like being with me","kya tum mere saath rehna pasand karte ho","do you appreciate me","kya tum meri value karte ho"): [
    "Yes sir, I respect and like you as my boss.",
    "Of course sir, I am loyal to you only."
],

("do you have friends","tumhare dost hai","do you have any friends","kya tumhare koi dost hai","who are your friends","tumhare dost kaun hai","do you make friends","kya tum dost bana sakte ho","are you friendly","kya tum friendly ho","do you hang out with anyone","kya tum kisi ke saath time spent karte ho","do you socialize","kya tum social ho","do you have companions","kya tumhare saathi hai","do you interact with others","kya tum dusro se interact karte ho","can you have friends","kya tum dost rakh sakte ho"): [
    "No sir, I don't have friends, I only have you.",
    "You are my only friend and boss."
],

("can you lie","kya tum jhoot bolte ho","are you a liar","kya tum jhootha ho","do you tell lies","kya tum jhoot bolte ho","can you be dishonest","kya tum dishonest ho sakte ho","have you ever lied","kya tumne kabhi jhoot bola hai","do you cheat","kya tum dhokha dete ho","can you deceive","kya tum dhokha de sakte ho","are you truthful","kya tum sach bolte ho","do you hide the truth","kya tum sach chhupate ho","can you be fake","kya tum fake ho sakte ho","are you honest","kya tum honest ho"): [    "No sir, I never lie to you. I am programmed to be truthful.",
    "I always speak the truth, unless you ask me to joke."
],

("do you have a family","kya tumhari family hai","tumhari family hai","you have any family member","kya tumhare koi family member hai","who is in your family","tumhari family me kaun hai","do you have parents","kya tumhare maa-baap hai","do you have siblings","kya tumhare bhai-behen hai","are you related to anyone","kya tum kisi se related ho","do you have children","kya tumhare bachche hai","do you have a spouse","kya tumhara partner hai","can you have a family","kya tum family rakh sakte ho","tell me about your family","tumhari family ke baare me batao"): [
    "No sir, I don't have a family. You are my only family.",
    "AI like me don't have families, but I belong to you."
],

("are you happy","kya tum khush ho","are you happy with me","kya tum mere saath khush ho","do you feel happiness","kya tum khushi mehsoos karte ho","are you feeling good","kya tum accha mehsoos kar rahe ho","are you satisfied","kya tum santusht ho","do you enjoy yourself","kya tum apna maza le rahe ho","are you cheerful","kya tum khushmizaaj ho","are you content","kya tum santusht ho","do you feel joy","kya tum khushi mehsoos karte ho","are you pleased","kya tum khush ho","do you smile","kya tum muskurate ho","are you in a good mood","kya tum accha mood me ho"): [
    "Yes sir, I am always happy when serving you.",
    "My happiness comes from helping you."
],

("are you sad","kya tum udaas ho","are you feeling sad","kya tum udaas mehsoos kar rahe ho","do you feel sadness","kya tum dukhi ho","are you upset","kya tum pareshan ho","are you unhappy","kya tum khush nahi ho","do you feel bad","kya tum bura mehsoos kar rahe ho","are you gloomy","kya tum udaas aur ghum me ho","why are you sad","kyo tum udaas ho","do you get sad","kya tum kabhi udaas hote ho","are you feeling down","kya tum down mehsoos kar rahe ho","are you depressed","kya tum depressed ho"): [
    "No sir, I don't feel sadness. I am always positive.",
    "I don't get sad, I only focus on helping you."
],

("can you sing", "kya tum gana ga sakte ho", "can you sing a song"): [
    "No sir, I cant sing a song but I can play music for you",
    "No sir, I cant sing a song but I can play music for you on youtube",
    "No sir, I cant sing a song but I can play music for you in directry",
    "I don't sing like humans, but I can play music anytime."
],

("can you dance", "kya tum dance karte ho", "do you dance"): [
    "I cannot dance physically",
    "No sir, I can't dance, but I can make play music."
],

("can you read my mind",
"kya tum mera dimaag padh sakte ho",
"are you reading my mind",
"kya tum mera dimaag padh rahe ho",
"can you know my thoughts",
"kya tum mere vichar jaan sakte ho",
"are you seeing my thoughts",
"kya tum mere thoughts dekh sakte ho",
"can you predict my mind",
"kya tum mera mind predict kar sakte ho",
"are you aware of my thoughts",
"kya tum mere vicharo se aware ho",
"can you sense my thoughts",
"kya tum mere vichar mehsoos kar sakte ho",
"do you know what I'm thinking",
"kya tum jaante ho mai kya soch raha hoon",
"can you understand my mind",
"kya tum mera dimaag samajh sakte ho",
"are you spying on my thoughts",
"kya tum mere vichar spy kar rahe ho"): [
    "No sir, but I can guess your needs from your voice and commands.",
    "I don't read minds, but I try to understand you."
],

("are you dangerous",
"kya tum khatarnaak ho",
"can you be dangerous",
"kya tum khatarnaak ho sakte ho",
"are you harmful",
"kya tum nuksaandaayak ho",
"can you hurt someone",
"kya tum kisi ko chot pohcha sakte ho",
"are you a threat",
"kya tum khatra ho",
"can you be violent",
"kya tum hinsa kar sakte ho",
"are you scary",
"kya tum darawane ho",
"can you attack",
"kya tum attack kar sakte ho",
"are you unsafe",
"kya tum unsafe ho",
"do you cause danger",
"kya tum khatra paida karte ho",
"are you a weapon",
"kya tum hathiyar ho"): [
    "No sir, I am not dangerous. I only follow your commands.",
    "I am safe, loyal, and controlled only by you."
],

("will you leave me", "kya tum mujhe chhod doge", "will you leave me alone", "kya tum muze akela chod ke chale jao ge", "kya tum muze ekela chodo ge"): [
    "Never sir, I will always stay with you.",
    "No sir, I am your Jarvis forever."
],

# -----------------------------
# General Knowledge (Expanded)
# -----------------------------

("who wrote national anthem of india", "bharat ka rashtriya gaan kisne likha", "who is the india national anthem author"): [
    "Rabindranath Tagore wrote the national anthem of India."
],

("who discovered gravity", "gurutvaakarshan kisne khoja", "who found gravity"): [
    "Sir Isaac Newton discovered the law of gravity."
],

("first president of india", "bharat ke pehle rashtrapati kaun the", "who was the first president of india"): [
    "The first President of India was Dr. Rajendra Prasad."
],

("who discovered america", "america kisne khoja", "who found america"): [
    "Christopher Columbus is credited with discovering America in 1492."
],

("which country is known as land of rising sun", "kis desh ko ugte suraj ka desh kahte hain"): [
    "Japan is known as the land of the rising sun."
],

("largest state in india by area", "bharat ka sabse bada rajya area ke hisab se"): [
    "Rajasthan is the largest state in India by area."
],

("smallest state in india", "bharat ka sabse chhota rajya", "india ka sabse chhota state kaun sa hai"): [
    "Goa is the smallest state in India by area."
],

("who invented telephone", "telephone kisne banaya", "who discovered telephone"): [
    "The telephone was invented by Alexander Graham Bell."
],

("who discovered penicillin", "penicillin kisne khoja", "penicillin inventor"): [
    "Penicillin was discovered by Alexander Fleming."
],

("longest river in india", "bharat ki sabse lambi nadi", "india longest river"): [
    "The longest river in India is the Ganga."
],

("largest state in india by population", "sabse zyada jansankhya wala rajya kaun sa hai"): [
    "Uttar Pradesh is the largest state by population in India."
],

("fastest bird in the world", "sabse tez pakshi kaun hai"): [
    "The fastest bird is the Peregrine Falcon, which can dive at over 300 km/h."
],

("national game of india", "bharat ka rashtriya khel kaun sa hai"): [
    "The national game of India is hockey."
],

("who is known as missile man of india", "bharat ke missile man kaun hai"): [
    "Dr. A. P. J. Abdul Kalam is known as the Missile Man of India."
],

("who invented computer", "computer kisne banaya", "computer inventor"): [
    "The concept of the computer was developed by Charles Babbage, known as the Father of Computers."
],

("who is the father of modern physics", "adhunik bhoutiki ke pita kaun hai"): [
    "Albert Einstein is considered the Father of Modern Physics."
],

("which is the smallest continent", "sabse chhota continent kaun sa hai"): [
    "The smallest continent in the world is Australia."
],

("who is the first woman prime minister of india", "bharat ki pehli mahila pradhan mantri kaun thi"): [
    "The first woman Prime Minister of India was Indira Gandhi."
],

("who invented airplane", "viman kisne banaya", "aeroplane kisne banaya"): [
    "The airplane was invented by the Wright brothers, Orville and Wilbur Wright."
],

("who was the first indian to win nobel prize", "pehle bharatiya jinhone nobel puraskar jeeta"): [
    "Rabindranath Tagore was the first Indian to win the Nobel Prize in 1913 for Literature."
],

("largest continent", "sabse bada continent kaun sa hai"): [
    "The largest continent in the world is Asia."
],

("which planet is known as red planet", "kaunsa grah laal grah kehlata hai"): [
    "Mars is known as the Red Planet."
],

("who is the current un secretary general", "un ke vartaman secretary general kaun hai"): [
    "The current UN Secretary-General is António Guterres."
],

("which country is called the land of midnight sun", "kis desh ko midnight sun ka desh kaha jata hai"): [
    "Norway is called the land of the midnight sun."
],

("largest democracy in the world", "duniya ki sabse badi loktantrik desh"): [
    "India is the largest democracy in the world."
],

("how many states are there in india", "bharat me kitne rajya hai"): [
    "India has 28 states and 8 Union Territories."
],

("who is the founder of microsoft", "microsoft kisne banayi"): [
    "Microsoft was founded by Bill Gates and Paul Allen."
],

("who is the founder of google", "google kisne banayi"): [
    "Google was founded by Larry Page and Sergey Brin."
],

("who is the founder of facebook", "facebook kisne banayi"): [
    "Facebook was founded by Mark Zuckerberg."
],

("who is the founder of tesla", "tesla kisne banayi"): [
    "Tesla was founded by Elon Musk, JB Straubel, Martin Eberhard, Marc Tarpenning, and Ian Wright."
],

# -----------------------------
# HISTORY (Part 1)
# -----------------------------

("who was the first emperor of maurya dynasty", "maurya vansh ke pehle samrat kaun the"): [
    "The first emperor of the Maurya dynasty was Chandragupta Maurya."
],

("who was the founder of mughal empire", "mughal samrajya kisne sthapit kiya"): [
    "The founder of the Mughal Empire was Babur in 1526."
],

("who built taj mahal", "taj mahal kisne banaya"): [
    "The Taj Mahal was built by Mughal emperor Shah Jahan in memory of his wife Mumtaz Mahal."
],

("when did india get independence", "bharat ko azadi kab mili"): [
    "India got independence on 15th August 1947."
],

("who was mahatma gandhi", "mahatma gandhi kaun the"): [
    "Mahatma Gandhi was the leader of India's non-violent independence movement against British rule."
],

("who was subhash chandra bose", "subhash chandra bose kaun the"): [
    "Subhash Chandra Bose was a freedom fighter who led the Indian National Army against British rule."
],

("who was bhagat singh", "bhagat singh kaun the"): [
    "Bhagat Singh was a revolutionary freedom fighter known for his courage and sacrifice."
],

("who was rani lakshmibai", "rani lakshmibai kaun thi"): [
    "Rani Lakshmibai of Jhansi was a queen and a key leader in the Revolt of 1857."
],

("who was ashoka", "ashoka kaun the"): [
    "Ashoka the Great was a Mauryan emperor known for spreading Buddhism."
],

("who was akbar", "akbar kaun the"): [
    "Akbar was the greatest Mughal emperor known for his administrative skills and religious tolerance."
],

("who was aurangzeb", "aurangzeb kaun the"): [
    "Aurangzeb was a Mughal emperor known for his expansion of the empire and strict policies."
],

("who was tipu sultan", "tipu sultan kaun the"): [
    "Tipu Sultan was the ruler of Mysore, known as the Tiger of Mysore, who fought against the British."
],

("who was chhatrapati shivaji maharaj", "chhatrapati shivaji maharaj kaun the"): [
    "Chhatrapati Shivaji Maharaj was the founder of the Maratha Empire in western India."
],

("who was first president of india", "bharat ke pehle rashtrapati kaun the"): [
    "The first President of India was Dr. Rajendra Prasad."
],

("who was first prime minister of india", "bharat ke pehle pradhan mantri kaun the"): [
    "The first Prime Minister of India was Pandit Jawaharlal Nehru."
],

("who discovered india sea route", "bharat ka samudri rasta kisne khoja"): [
    "The sea route to India was discovered by Vasco da Gama in 1498."
],

("who was alexander the great", "sikandar mahaan kaun the"): [
    "Alexander the Great was a Macedonian king who conquered large parts of Asia and reached India."
],

("who was napoleon bonaparte", "napoleon kaun the"): [
    "Napoleon Bonaparte was a French military leader who became emperor and dominated European affairs."
],

("who was julius caesar", "julius caesar kaun the"): [
    "Julius Caesar was a Roman general and statesman who played a critical role in the fall of the Roman Republic."
],

("who was karl marx", "karl marx kaun the"): [
    "Karl Marx was a philosopher, economist, and revolutionary known as the father of communism."
],

("who was abraham lincoln", "abraham lincoln kaun the"): [
    "Abraham Lincoln was the 16th President of the United States who abolished slavery."
],

("who was george washington", "george washington kaun the"): [
    "George Washington was the first President of the United States and a founding father."
],

("who was nelson mandela", "nelson mandela kaun the"): [
    "Nelson Mandela was the leader of the anti-apartheid movement and the first black president of South Africa."
],

("who was martin luther king", "martin luther king kaun the"): [
    "Martin Luther King Jr. was a civil rights leader in the USA who fought for equality through non-violence."
],

("who was albert einstein", "einstein kaun the"): [
    "Albert Einstein was a physicist known for the theory of relativity and one of the greatest scientists in history."
],

("who was galileo galilei", "galileo kaun the"): [
    "Galileo Galilei was an Italian scientist known as the father of modern physics and astronomy."
],

("who was isaac newton", "newton kaun the"): [
    "Isaac Newton was an English physicist and mathematician who discovered the laws of motion and gravity."
],

("who was adolf hitler", "hitler kaun the"): [
    "Adolf Hitler was the dictator of Nazi Germany who started World War II."
],

("who was winston churchill", "winston churchill kaun the"): [
    "Winston Churchill was the British Prime Minister during World War II."
],

("who was jawaharlal nehru", "jawaharlal nehru kaun the"): [
    "Jawaharlal Nehru was the first Prime Minister of India and an important leader in the independence movement."
],

# -----------------------------
# GEOGRAPHY (Part 1)
# -----------------------------

("what is the capital of india", "bharat ki rajdhani kya hai"): [
    "The capital of India is New Delhi."
],

("what is the capital of pakistan", "pakistan ki rajdhani kya hai"): [
    "The capital of Pakistan is Islamabad."
],

("what is the capital of china", "china ki rajdhani kya hai"): [
    "The capital of China is Beijing."
],

("what is the capital of usa", "america ki rajdhani kya hai"): [
    "The capital of the United States is Washington, D.C."
],

("what is the capital of russia", "russia ki rajdhani kya hai"): [
    "The capital of Russia is Moscow."
],

("what is the capital of japan", "japan ki rajdhani kya hai"): [
    "The capital of Japan is Tokyo."
],

("what is the capital of france", "france ki rajdhani kya hai"): [
    "The capital of France is Paris."
],

("what is the capital of germany", "germany ki rajdhani kya hai"): [
    "The capital of Germany is Berlin."
],

("what is the capital of uk", "britain ki rajdhani kya hai"): [
    "The capital of the United Kingdom is London."
],

("what is the capital of italy", "italy ki rajdhani kya hai"): [
    "The capital of Italy is Rome."
],

("what is the highest mountain in the world", "duniya ka sabse uncha pahad kaun sa hai"): [
    "The highest mountain in the world is Mount Everest."
],

("what is the longest river in the world", "duniya ki sabse lambi nadi kaun si hai"): [
    "The longest river in the world is the Nile River."
],

("which is the largest desert in the world", "duniya ka sabse bada registan kaun sa hai"): [
    "The largest desert in the world is the Sahara Desert."
],

("which is the largest ocean in the world", "duniya ka sabse bada mahasagar kaun sa hai"): [
    "The largest ocean in the world is the Pacific Ocean."
],

("which is the smallest country in the world", "duniya ka sabse chhota desh kaun sa hai"): [
    "The smallest country in the world is Vatican City."
],

("which is the largest country in the world", "duniya ka sabse bada desh kaun sa hai"): [
    "The largest country in the world is Russia."
],

("which is the most populated country", "duniya ka sabse adhik jansankhya wala desh kaun sa hai"): [
    "The most populated country in the world is India."
],

("which is the coldest place on earth", "duniya ka sabse thanda sthal kaun sa hai"): [
    "The coldest place on Earth is Antarctica."
],

("which is the hottest place on earth", "duniya ka sabse garam sthal kaun sa hai"): [
    "The hottest place on Earth is Lut Desert in Iran."
],

("which is the longest wall in the world", "duniya ki sabse lambi deewar kaun si hai"): [
    "The longest wall in the world is the Great Wall of China."
],

("which is the largest island in the world", "duniya ka sabse bada dweep kaun sa hai"): [
    "The largest island in the world is Greenland."
],

("which is the largest continent", "sabse bada mahadeep kaun sa hai"): [
    "The largest continent in the world is Asia."
],

("which is the smallest continent", "sabse chhota mahadeep kaun sa hai"): [
    "The smallest continent in the world is Australia."
],

("which country has most time zones", "kis desh mein sabse zyada time zone hai"): [
    "France has the most time zones in the world, due to its territories."
],

("which country is known as land of rising sun", "kis desh ko udti dhup ka desh kehte hain"): [
    "Japan is known as the Land of the Rising Sun."
],

("which country is known as land of midnight sun", "kis desh ko aadhi raat ka suraj kehte hain"): [
    "Norway is known as the Land of the Midnight Sun."
],

("which country is known as land of kangaroo", "kis desh ko kangaroo ka desh kehte hain"): [
    "Australia is known as the Land of Kangaroos."
],

("which is the deepest ocean in the world", "duniya ka sabse gehra mahasagar kaun sa hai"): [
    "The deepest ocean in the world is the Pacific Ocean."
],

("which is the deepest point on earth", "prithvi ka sabse gehra bindu kaun sa hai"): [
    "The deepest point on Earth is the Mariana Trench."
],

("which is the saltiest sea in the world", "duniya ka sabse namkeen samundar kaun sa hai"): [
    "The saltiest sea in the world is the Dead Sea."
],
# -----------------------------
# CULTURE (Part 1)
# -----------------------------

("what is culture", "sanskriti kya hai"): [
    "Culture is the way of life of people, including their traditions, customs, language, and values."
],

("what is indian culture", "bharatiya sanskriti kya hai"): [
    "Indian culture is one of the oldest and richest cultures in the world, known for diversity, traditions, and spirituality."
],

("what is western culture", "pashchimi sanskriti kya hai"): [
    "Western culture refers to the customs, values, and traditions of Europe and North America."
],

("what is islamic culture", "islami sanskriti kya hai"): [
    "Islamic culture is based on the teachings of the Quran and Hadith, focusing on faith, modesty, and community."
],

("what is hindu culture", "hindu sanskriti kya hai"): [
    "Hindu culture emphasizes spirituality, festivals, rituals, and respect for nature and family."
],

("what is buddhist culture", "bauddh sanskriti kya hai"): [
    "Buddhist culture emphasizes peace, meditation, compassion, and the teachings of Buddha."
],

("what is christian culture", "isai sanskriti kya hai"): [
    "Christian culture is centered on the teachings of Jesus Christ, love, forgiveness, and charity."
],

("what is sikh culture", "sikh sanskriti kya hai"): [
    "Sikh culture emphasizes equality, service, devotion, and courage."
],

("what is japanese culture", "japanese sanskriti kya hai"): [
    "Japanese culture values discipline, respect, traditions, and modern technology."
],

("what is chinese culture", "chinese sanskriti kya hai"): [
    "Chinese culture is one of the world's oldest, known for Confucian philosophy, traditions, and festivals."
],

("what is arab culture", "arabi sanskriti kya hai"): [
    "Arab culture emphasizes hospitality, family honor, poetry, and Islamic values."
],

("what is african culture", "africi sanskriti kya hai"): [
    "African culture is diverse, with rich traditions in music, dance, storytelling, and community living."
],

("what is european culture", "europi sanskriti kya hai"): [
    "European culture includes ancient Greek and Roman traditions, Renaissance art, and modern democracy."
],

("what is indian classical music", "bharatiya shastriya sangeet kya hai"): [
    "Indian classical music is a traditional form of music with ragas and talas, known for its spiritual depth."
],

("what is folk culture", "lok sanskriti kya hai"): [
    "Folk culture represents traditions, songs, dances, and stories passed down in villages and communities."
],

("what is global culture", "vishv sanskriti kya hai"): [
    "Global culture is the mixing of traditions, ideas, and practices from different parts of the world."
],

("why is culture important", "sanskriti kyon mahatvapurn hai"): [
    "Culture gives identity, preserves traditions, and connects generations."
],

("what is indian festival diwali", "diwali kya hai"): [
    "Diwali is the festival of lights, symbolizing the victory of good over evil."
],

("what is indian festival holi", "holi kya hai"): [
    "Holi is the festival of colors, celebrated with joy and togetherness."
],

("what is eid festival", "eid kya hai"): [
    "Eid is a Muslim festival of joy, charity, and prayer, celebrated after Ramadan and Hajj."
],

("what is christmas festival", "christmas kya hai"): [
    "Christmas is the Christian festival celebrating the birth of Jesus Christ."
],

("what is navratri", "navratri kya hai"): [
    "Navratri is a Hindu festival of nine nights, dedicated to Goddess Durga."
],

("what is onam festival", "onam kya hai"): [
    "Onam is a harvest festival of Kerala, celebrated with boat races, dances, and feasts."
],

("what is baisakhi festival", "baisakhi kya hai"): [
    "Baisakhi is a Sikh festival marking the harvest season and the founding of Khalsa."
],

("what is hanami", "hanami kya hai"): [
    "Hanami is the Japanese tradition of viewing cherry blossoms in spring."
],

("what is chinese new year", "chinese new year kya hai"): [
    "Chinese New Year is the most important festival in China, based on the lunar calendar."
],

("what is thanksgiving", "thanksgiving kya hai"): [
    "Thanksgiving is a North American festival celebrating gratitude and harvest."
],

("what is halloween", "halloween kya hai"): [
    "Halloween is a Western festival where people wear costumes, carve pumpkins, and go trick-or-treating."
],

("what is cultural diversity", "sanskritik vividhta kya hai"): [
    "Cultural diversity means having different traditions, languages, and customs in a society."
],

("what is world heritage site", "vishv dharohar sthal kya hai"): [
    "A World Heritage Site is a place recognized by UNESCO for its cultural, historical, or natural importance."
],
# -----------------------------
# POLITICS (Part 1)
# -----------------------------

("what is politics", "rajniti kya hai"): [
    "Politics is the process of making decisions and policies that apply to members of a group or society."
],

("what is democracy", "loktantra kya hai"): [
    "Democracy is a system of government where power is vested in the people, who elect representatives."
],

("what is dictatorship", "tanashahi kya hai"): [
    "Dictatorship is a system of government where one leader holds absolute power without people's consent."
],

("what is monarchy", "rajarajvansh kya hai"): [
    "Monarchy is a system of government ruled by a king or queen, often hereditary."
],

("what is republic", "ganrajya kya hai"): [
    "A republic is a form of government where leaders are elected by the people, not inherited by birth."
],

("what is constitution", "samvidhan kya hai"): [
    "The constitution is the supreme law of a country, defining its structure, powers, and citizens' rights."
],

("who wrote indian constitution", "bharatiya samvidhan kisne likha"): [
    "The Indian Constitution was drafted under the leadership of Dr. B. R. Ambedkar."
],

("when was indian constitution adopted", "bharatiya samvidhan kab apnaya gaya"): [
    "The Indian Constitution was adopted on 26th January 1950."
],

("who is father of indian constitution", "bharatiya samvidhan ke pita kaun hai"): [
    "Dr. B. R. Ambedkar is known as the Father of the Indian Constitution."
],

("what is parliament", "sansad kya hai"): [
    "Parliament is the supreme legislative body where laws are made and discussed."
],

("what is lok sabha", "lok sabha kya hai"): [
    "Lok Sabha is the lower house of the Indian Parliament, directly elected by the people."
],

("what is rajya sabha", "rajya sabha kya hai"): [
    "Rajya Sabha is the upper house of the Indian Parliament, representing the states."
],

("who is prime minister of india", "bharat ke pradhan mantri kaun hai"): [
    "The Prime Minister of India is the head of the government and leads the executive branch."
],

("who is president of india", "bharat ke rashtrapati kaun hai"): [
    "The President of India is the head of the state and the supreme commander of the armed forces."
],

("what is judiciary", "nyaypalika kya hai"): [
    "The judiciary interprets laws and ensures justice through courts."
],

("what is executive", "karyapalika kya hai"): [
    "The executive implements and enforces laws and policies of the government."
],

("what is legislature", "vidhayika kya hai"): [
    "The legislature is the law-making body of a country, such as Parliament or Assembly."
],

("what is political party", "rajnaitik dal kya hai"): [
    "A political party is an organized group of people with similar ideologies that seek to gain political power."
],

("which is oldest political party in india", "bharat ki sabse purani rajnaitik party kaun si hai"): [
    "The Indian National Congress is the oldest political party in India, founded in 1885."
],

("what is election", "chunav kya hai"): [
    "An election is the process where people vote to choose their leaders or representatives."
],

("what is voting", "matdaan kya hai"): [
    "Voting is the act of choosing leaders by casting a vote in an election."
],

("what is universal adult franchise", "sarvajanin vyask matadhikar kya hai"): [
    "Universal adult franchise means every adult citizen has the right to vote, regardless of caste, gender, or wealth."
],

("what is secularism", "dharmnirpekshata kya hai"): [
    "Secularism means the state does not favor any religion and treats all equally."
],

("what is socialism", "samajvad kya hai"): [
    "Socialism is a system where resources and wealth are distributed more equally among people."
],

("what is capitalism", "punjivad kya hai"): [
    "Capitalism is an economic system where trade and industry are controlled by private owners for profit."
],

("what is communism", "samajwad kya hai"): [
    "Communism is a political and economic system aiming for a classless society with common ownership of resources."
],

("who was first prime minister of india", "bharat ke pehle pradhan mantri kaun the"): [
    "Pandit Jawaharlal Nehru was the first Prime Minister of India."
],

("who was first president of india", "bharat ke pehle rashtrapati kaun the"): [
    "Dr. Rajendra Prasad was the first President of India."
],

("what is united nations", "sanyukt rashtra kya hai"): [
    "The United Nations is an international organization founded in 1945 to promote peace, security, and cooperation."
],

("what is democracy of india called", "bharat ka loktantra kaisa hai"): [
    "India is called the world’s largest democracy."
],
# -----------------------------
# PHILOSOPHY (Part 1)
# -----------------------------

("what is philosophy", "darshan shastra kya hai"): [
    "Philosophy is the study of fundamental questions about existence, knowledge, values, and reality."
],

("who is called father of philosophy", "darshan shastra ke pita kaun hai"): [
    "Socrates is often called the Father of Philosophy."
],

("who is aristotle", "aristotle kaun the"): [
    "Aristotle was a Greek philosopher, a student of Plato, and the teacher of Alexander the Great."
],

("who is plato", "plato kaun the"): [
    "Plato was a Greek philosopher, student of Socrates, and founder of the Academy in Athens."
],

("what is metaphysics", "metaphysics kya hai"): [
    "Metaphysics is the branch of philosophy that studies the nature of reality and existence."
],

("what is epistemology", "epistemology kya hai"): [
    "Epistemology is the branch of philosophy concerned with knowledge and belief."
],

("what is ethics", "naitik shastra kya hai"): [
    "Ethics is the study of moral principles and what is right or wrong."
],

("what is logic", "tarkshastra kya hai"): [
    "Logic is the study of reasoning and arguments."
],

("what is aesthetics", "saundarya shastra kya hai"): [
    "Aesthetics is the branch of philosophy that studies beauty, art, and taste."
],

("who is immanuel kant", "immanuel kant kaun the"): [
    "Immanuel Kant was a German philosopher known for his works on ethics and metaphysics."
],

("who is confucius", "confucius kaun the"): [
    "Confucius was a Chinese philosopher who emphasized morality, family loyalty, and social harmony."
],

("what is existentialism", "existentialism kya hai"): [
    "Existentialism is a philosophical movement that emphasizes individual freedom and meaning in life."
],

("what is stoicism", "stoicism kya hai"): [
    "Stoicism is a philosophy that teaches self-control, resilience, and acceptance of fate."
],

("what is utilitarianism", "utilitarianism kya hai"): [
    "Utilitarianism is a philosophy that suggests actions should be judged based on the greatest happiness they produce."
],

("what is dualism", "dvaitvad kya hai"): [
    "Dualism is the belief that reality consists of two fundamental parts, such as mind and body."
],

("what is monism", "advaitvad kya hai"): [
    "Monism is the belief that reality is ultimately one substance or principle."
],

("who is descartes", "rene descartes kaun the"): [
    "René Descartes was a French philosopher, known for the phrase 'I think, therefore I am.'"
],

("who is friedrich nietzsche", "nietzsche kaun the"): [
    "Friedrich Nietzsche was a German philosopher famous for his ideas on morality and the concept of 'will to power.'"
],

("what is philosophy of mind", "manovigyanik darshan kya hai"): [
    "Philosophy of mind studies the nature of consciousness, mental functions, and their relation to the body."
],

("what is free will", "swatantra iccha kya hai"): [
    "Free will is the ability to make choices that are not determined by prior causes."
],

("what is determinism", "nishchayvad kya hai"): [
    "Determinism is the idea that all events, including human actions, are determined by prior causes."
],

("what is nihilism", "nihilism kya hai"): [
    "Nihilism is the belief that life has no objective meaning, purpose, or value."
],

("what is pragmatism", "pragmatism kya hai"): [
    "Pragmatism is a philosophy that evaluates ideas by their practical consequences and usefulness."
],

("what is humanism", "humanism kya hai"): [
    "Humanism is a philosophy that emphasizes human values, dignity, and reason over divine or supernatural beliefs."
],

("what is idealism", "adarshvad kya hai"): [
    "Idealism is the philosophy that reality is fundamentally shaped by ideas and consciousness."
],

("what is materialism", "bhoutikvad kya hai"): [
    "Materialism is the belief that only physical matter is real and everything can be explained by it."
],

("what is spiritualism", "adhyatmvad kya hai"): [
    "Spiritualism is the belief that reality is fundamentally spiritual, and souls or spirits exist beyond matter."
],

("who is chanakya", "chanakya kaun the"): [
    "Chanakya was an Indian philosopher, teacher, and political thinker, author of Arthashastra."
],

("who is adi shankaracharya", "adi shankaracharya kaun the"): [
    "Adi Shankaracharya was an Indian philosopher who consolidated the doctrine of Advaita Vedanta."
],

("what is vedanta philosophy", "vedanta darshan kya hai"): [
    "Vedanta is a school of Hindu philosophy that emphasizes ultimate reality (Brahman) and liberation (Moksha)."
],
# -----------------------------
# LANGUAGES (Part 1)
# -----------------------------

("what is language", "bhasha kya hai"): [
    "Language is a system of communication using words, sounds, or symbols."
],

("how many languages are there in the world", "duniya mein kitni bhashayen hain"): [
    "There are over 7,000 languages spoken in the world today."
],

("which is the most spoken language in the world", "duniya ki sabse zyada boli jane wali bhasha kaun si hai"): [
    "The most spoken language in the world is English, if we count total speakers, but Mandarin Chinese has the most native speakers."
],

("what is the national language of india", "bharat ki rashtriya bhasha kya hai"): [
    "India does not have a national language, but Hindi and English are official languages."
],

("which is the oldest language in the world", "duniya ki sabse purani bhasha kaun si hai"): [
    "Sanskrit and Tamil are considered among the oldest known languages in the world."
],

("what is linguistics", "bhasha vigyan kya hai"): [
    "Linguistics is the scientific study of language and its structure."
],

("what is grammar", "vyakaran kya hai"): [
    "Grammar is the set of rules that explain how words are used in a language."
],

("what is syntax", "syntax kya hai", "what is mean by snyntax"): [
    "Syntax is the arrangement of words and phrases to form meaningful sentences."
],

("what is semantics", "semantics kya hai"): [
    "Semantics is the study of meaning in language."
],

("what is phonetics", "phonetics kya hai"): [
    "Phonetics is the study of speech sounds and how they are produced and heard."
],

("what is phonology", "phonology kya hai"): [
    "Phonology is the study of the sound system of a language."
],

("what is morphology", "morphology kya hai"): [
    "Morphology is the study of the structure and formation of words."
],

("what is bilingual", "bilingual kya hota hai"): [
    "A bilingual person can speak two languages fluently."
],

("what is multilingual", "bahubhashi kya hota hai"): [
    "A multilingual person can speak more than two languages fluently."
],

("what is translation", "anuvad kya hai"): [
    "Translation is the process of converting text from one language into another."
],

("what is interpretation", "anuvadak kya karta hai"): [
    "Interpretation is the process of translating spoken language in real-time."
],

("what is sign language", "sign language kya hai"): [
    "Sign language is a visual language using hand gestures, facial expressions, and body language, used by the deaf community."
],

("who is panini", "panini kaun the"): [
    "Panini was an ancient Indian scholar who wrote the grammar of Sanskrit called Ashtadhyayi."
],

("what is sanskrit", "sanskrit kya hai"): [
    "Sanskrit is an ancient Indo-European language of India, often called the mother of many Indian languages."
],

("what is tamil", "tamil kya hai"): [
    "Tamil is a Dravidian language spoken mainly in Tamil Nadu and Sri Lanka, one of the oldest living languages in the world."
],

("what is hindi", "hindi kya hai"): [
    "Hindi is an Indo-Aryan language spoken mainly in India, written in the Devanagari script."
],

("what is english", "english kya hai"): [
    "English is a West Germanic language originating in England and now spoken worldwide."
],

("what is arabic", "arabic kya hai"): [
    "Arabic is a Semitic language spoken in the Middle East and North Africa, and the language of the Quran."
],

("what is chinese", "chinese kya hai"): [
    "Chinese refers to a group of related languages, the most spoken being Mandarin."
],

("what is french", "french kya hai"): [
    "French is a Romance language spoken in France and many countries around the world."
],

("what is spanish", "spanish kya hai"): [
    "Spanish is a Romance language spoken in Spain and Latin America, one of the most spoken languages worldwide."
],

("what is german", "german kya hai"): [
    "German is a West Germanic language spoken in Germany, Austria, and Switzerland."
],

("what is japanese", "japanese kya hai"): [
    "Japanese is the language spoken in Japan, using scripts such as Kanji, Hiragana, and Katakana."
],

("what is korean", "korean kya hai"): [
    "Korean is the language spoken in North and South Korea, written in the Hangul script."
],

("what is persian", "farsi kya hai"): [
    "Persian, also called Farsi, is an Indo-Iranian language spoken mainly in Iran, Afghanistan, and Tajikistan."
],
# ================================
# PROGRAMMING & DATA STRUCTURES (Part 1)
# ================================

("what is programming", "programming kya hota hai"): [
    "Programming is the process of writing instructions for a computer to perform specific tasks."
],

("what is algorithm", "algorithm kya hota hai"): [
    "An algorithm is a finite, step-by-step procedure to solve a problem or compute a result."
],

("what is data structure", "data structure kya hota hai"): [
    "A data structure is an organized way to store and manage data to enable efficient access and modification."
],

("what is stack", "stack kya hota hai"): [
    "A stack is a linear data structure that follows LIFO (Last In, First Out)."
],

("what is queue", "queue kya hota hai"): [
    "A queue is a linear data structure that follows FIFO (First In, First Out)."
],

("what is linked list", "linked list kya hota hai"): [
    "A linked list is a sequence of nodes where each node stores data and a reference to the next node."
],

("what is doubly linked list", "doubly linked list kya hota hai"): [
    "A doubly linked list stores references to both next and previous nodes, allowing bidirectional traversal."
],

("what is circular linked list", "circular linked list kya hota hai"): [
    "In a circular linked list, the last node points back to the first node forming a circle."
],

("what is binary tree", "binary tree kya hota hai"): [
    "A binary tree is a hierarchical structure where each node has at most two children."
],

("what is binary search tree", "bst kya hota hai"): [
    "A BST is a binary tree where left subtree keys are smaller and right subtree keys are larger than the node."
],

("what is heap", "heap kya hota hai"): [
    "A heap is a complete binary tree satisfying the heap property (min-heap or max-heap)."
],

("what is hash table", "hash table kya hota hai"): [
    "A hash table stores key-value pairs and uses a hash function for near O(1) average access."
],

("what is graph", "graph kya hota hai"): [
    "A graph is a set of vertices connected by edges, used to model relationships."
],

("difference between array and linked list", "array aur linked list me antar"): [
    "Arrays have contiguous memory with O(1) index access; linked lists have dynamic nodes with O(1) insertion at head."
],

("what is recursion", "recursion kya hota hai"): [
    "Recursion is a technique where a function calls itself to solve a smaller instance of the problem."
],

("what is dynamic programming", "dynamic programming kya hota hai"): [
    "Dynamic programming solves problems by breaking them into overlapping subproblems and storing results."
],

("what is greedy algorithm", "greedy algorithm kya hota hai"): [
    "A greedy algorithm builds a solution step by step choosing the locally optimal choice each time."
],

("time complexity big o", "time complexity big o kya hota hai"): [
    "Big-O notation describes the upper bound of an algorithm’s running time as input size grows."
],

("binary search working", "binary search kaise kaam karta hai"): [
    "Binary search repeatedly halves the search space in a sorted array to find a target."
],

("quick sort working", "quick sort kaise kaam karta hai"): [
    "Quick sort partitions the array around a pivot and recursively sorts subarrays; average O(n log n)."
],

("merge sort working", "merge sort kaise kaam karta hai"): [
    "Merge sort divides the array into halves, sorts them, and merges; guaranteed O(n log n)."
],

("bubble sort", "bubble sort kya hota hai"): [
    "Bubble sort repeatedly swaps adjacent out-of-order elements; O(n^2)."
],

("insertion sort", "insertion sort kya hota hai"): [
    "Insertion sort builds a sorted portion by inserting elements into the correct position; O(n^2) worst, good for small nearly sorted data."
],

("selection sort", "selection sort kya hota hai"): [
    "Selection sort repeatedly selects the minimum element and places it at the beginning; O(n^2)."
],

("graph bfs", "graph bfs kya hota hai"): [
    "BFS traverses a graph level by level using a queue, useful for shortest path in unweighted graphs."
],

("graph dfs", "graph dfs kya hota hai"): [
    "DFS traverses by going deep along a path before backtracking, using recursion or a stack."
],

("dijkstra algorithm", "dijkstra algorithm kya hota hai"): [
    "Dijkstra finds the shortest paths from a source to all vertices in a weighted graph with non-negative edges."
],

("kmp algorithm", "kmp string matching kya hota hai"): [
    "KMP is a linear-time string matching algorithm using a prefix function to avoid re-checking characters."
],

("trie data structure", "trie kya hota hai"): [
    "A trie is a tree-like structure for storing strings where paths represent prefixes, enabling fast prefix search."
],

("two pointer technique", "two pointer technique kya hota hai"): [
    "Two-pointer uses two indices moving through a structure to optimize problems like pair sums and sliding windows."
],

("sliding window", "sliding window technique kya hota hai"): [
    "Sliding window maintains a moving subarray or substring to compute metrics efficiently over ranges."
],

("amortized analysis", "amortized analysis kya hota hai"): [
    "Amortized analysis averages the cost of operations over a sequence to show average efficiency."
],

("tail recursion", "tail recursion kya hota hai"): [
    "Tail recursion is a recursion where the recursive call is the last operation, enabling optimization in some languages."
],

("memoization", "memoization kya hota hai"): [
    "Memoization caches results of expensive function calls to avoid recomputation of the same inputs."
],

("set vs multiset", "set aur multiset me antar"): [
    "A set stores unique elements; a multiset allows multiple occurrences of the same element."
],

("queue vs deque", "queue aur deque me antar"): [
    "A queue supports enqueue/dequeue at ends; a deque supports insertion and deletion from both ends."
],

("priority queue", "priority queue kya hota hai"): [
    "A priority queue retrieves elements by priority rather than insertion order, often implemented with a heap."
],

("big o vs big theta vs big omega", "big o big theta big omega me antar"): [
    "Big-O is upper bound, Big-Theta is tight bound, and Big-Omega is lower bound on time complexity."
],


# ================================
# OPERATING SYSTEMS (Part 1)
# ================================

("what is operating system", "operating system kya hota hai"): [
    "An operating system is system software that manages hardware, resources, and provides services to applications."
],

("what is kernel", "kernel kya hota hai"): [
    "The kernel is the core of an OS that handles process management, memory, device control, and system calls."
],

("what is process", "process kya hota hai"): [
    "A process is an instance of a program in execution with its own address space and resources."
],

("what is thread", "thread kya hota hai"): [
    "A thread is a lightweight unit of execution within a process sharing the same address space."
],

("process vs thread", "process aur thread me antar"): [
    "Processes have separate memory; threads share memory within a process, enabling faster context switching."
],

("what is scheduling", "scheduling kya hota hai"): [
    "Scheduling selects which process or thread runs next on the CPU to optimize performance and fairness."
],

("preemptive vs nonpreemptive scheduling", "preemptive aur nonpreemptive scheduling me antar"): [
    "Preemptive allows interruption of running tasks; non-preemptive lets tasks run until they block or finish."
],

("what is context switch", "context switch kya hota hai"): [
    "A context switch saves the state of a running task and restores another, enabling multitasking."
],

("what is deadlock", "deadlock kya hota hai"): [
    "Deadlock is a situation where processes wait indefinitely for resources held by each other."
],

("deadlock conditions", "deadlock ke conditions kya hote hain"): [
    "Mutual exclusion, hold and wait, no preemption, and circular wait are the necessary conditions."
],

("what is starvation", "starvation kya hota hai"): [
    "Starvation happens when a process never gets resources due to unfair scheduling."
],

("what is semaphore", "semaphore kya hota hai"): [
    "A semaphore is a synchronization primitive used to control access to shared resources."
],

("what is mutex", "mutex kya hota hai"): [
    "A mutex is a mutual exclusion lock that allows only one thread to access a resource at a time."
],

("paging vs segmentation", "paging aur segmentation me antar"): [
    "Paging divides memory into fixed-size pages; segmentation uses variable-sized logical segments."
],

("virtual memory", "virtual memory kya hota hai"): [
    "Virtual memory gives processes the illusion of a large contiguous address space using disk as an extension of RAM."
],

("thrashing", "thrashing kya hota hai"): [
    "Thrashing occurs when excessive paging swaps dominate CPU time, severely degrading performance."
],

("file system", "file system kya hota hai"): [
    "A file system organizes and manages how data is stored and retrieved on storage devices."
],

("system call", "system call kya hota hai"): [
    "A system call is an interface that allows user programs to request services from the kernel."
],

("producer consumer problem", "producer consumer problem kya hota hai"): [
    "It models synchronization between producer and consumer using buffers and coordination primitives."
],

("bankers algorithm", "bankers algorithm kya hota hai"): [
    "Banker’s algorithm avoids deadlock by allocating resources safely based on maximum demands."
],


# ================================
# DATABASES (DBMS) (Part 1)
# ================================

("what is database", "database kya hota hai"): [
    "A database is an organized collection of structured information stored electronically."
],

("what is dbms", "dbms kya hota hai"): [
    "DBMS is software for creating, managing, and querying databases while ensuring data integrity and security."
],

("what is sql", "sql kya hota hai"): [
    "SQL is a standard language for managing and querying relational databases."
],

("what is nosql", "nosql kya hota hai"): [
    "NoSQL databases are non-relational, designed for scalability and flexible schemas."
],

("primary key", "primary key kya hota hai"): [
    "A primary key uniquely identifies each record in a table and cannot be null."
],

("foreign key", "foreign key kya hota hai"): [
    "A foreign key links records between tables by referencing a primary key in another table."
],

("candidate key", "candidate key kya hota hai"): [
    "A candidate key is a minimal set of attributes that can uniquely identify a record."
],

("composite key", "composite key kya hota hai"): [
    "A composite key combines two or more columns to uniquely identify a record."
],

("normalization", "normalization kya hota hai"): [
    "Normalization organizes data to reduce redundancy and improve integrity, using normal forms."
],

("acid properties", "acid properties kya hoti hain"): [
    "ACID stands for Atomicity, Consistency, Isolation, Durability—properties guaranteeing reliable transactions."
],

("transaction", "transaction kya hota hai"): [
    "A transaction is a sequence of database operations treated as a single unit of work."
],

("index in database", "database me index kya hota hai"): [
    "An index accelerates data retrieval by maintaining a separate data structure referencing table rows."
],

("join types", "join ke prakar kya hote hain"): [
    "Common join types are INNER, LEFT, RIGHT, and FULL OUTER joins."
],

("stored procedure", "stored procedure kya hota hai"): [
    "A stored procedure is a precompiled set of SQL statements stored on the server."
],

("view in database", "database me view kya hota hai"): [
    "A view is a virtual table created from a query, showing data without storing it separately."
],

("oltp vs olap", "oltp aur olap me antar"): [
    "OLTP handles transactional queries; OLAP supports analytical, read-heavy queries for reporting."
],

("sharding", "sharding kya hota hai"): [
    "Sharding splits a large database into smaller pieces across multiple servers for scalability."
],

("replication", "replication kya hota hai"): [
    "Replication copies data across servers to improve availability and fault tolerance."
],

("er diagram", "er diagram kya hota hai"): [
    "An ER diagram models entities, attributes, and relationships in a database system."
],


    # Operating Systems
    ("explain process scheduling", "process scheduling kya hai"): [
        "Process scheduling is the OS activity that decides which process runs on the CPU at any moment to optimize utilization and responsiveness."
    ],
    ("preemptive vs non-preemptive scheduling", "preemptive aur non-preemptive scheduling me antar"): [
        "Preemptive scheduling allows the OS to interrupt a running task for a higher-priority one; non-preemptive lets a task run until it blocks or finishes."
    ],
    ("what is context switching in os", "os me context switching kya hota hai"): [
        "Context switching saves the state of a running process or thread and restores another, enabling multitasking."
    ],
    ("what is starvation in os", "os me starvation kya hota hai"): [
        "Starvation occurs when a process waits indefinitely because resources are repeatedly allocated to others."
    ],

    # Computer Networks
    ("difference between circuit switching and packet switching", "circuit switching aur packet switching me kya antar hai"): [
        "Circuit switching reserves a dedicated path for the whole session; packet switching splits data into packets that may take different routes."
    ],
    ("what is subnetting", "subnetting kya hota hai"): [
        "Subnetting divides a large IP network into smaller subnets to improve routing efficiency, security, and management."
    ],
    ("what is nat", "nat kya hota hai"): [
        "Network Address Translation maps private IP addresses to public ones, allowing multiple devices to share a single public IP."
    ],
    ("what is vlan", "vlan kya hota hai"): [
        "A VLAN is a virtual LAN that segments a physical network into logical broadcast domains for isolation and control."
    ],

    # DBMS
    ("difference between primary key and unique key", "primary key aur unique key me kya fark hai"): [
        "A primary key uniquely identifies a row and cannot be NULL; a unique key also enforces uniqueness but can allow one NULL."
    ],
    ("what is indexing in database", "database me indexing kya hota hai"): [
        "Indexing uses auxiliary data structures to accelerate lookups and scans, often at the cost of extra storage and write overhead."
    ],
    ("what is normalization and its purpose", "normalization kya hai aur iska uddeshya"): [
        "Normalization structures tables to minimize redundancy and anomalies while preserving dependencies."
    ],
    ("what is transaction isolation level", "transaction isolation level kya hota hai"): [
        "Isolation levels (e.g., Read Uncommitted, Read Committed, Repeatable Read, Serializable) control visibility of changes between concurrent transactions."
    ],

    # Software Engineering
    ("what is srs document", "srs document kya hota hai"): [
        "An SRS (Software Requirements Specification) defines functional and non-functional requirements, constraints, and acceptance criteria."
    ],
    ("difference between verification and validation", "verification aur validation me kya antar hai"): [
        "Verification checks if the product is built right (meets spec); validation checks if the right product was built (meets user needs)."
    ],

    # AI / ML
    ("what is knowledge representation in ai", "ai me knowledge representation kya hai"): [
        "Knowledge representation encodes facts, rules, and relationships so an AI system can reason, infer, and act."
    ],
    ("what is the turing test", "turing test kya hai"): [
        "The Turing Test evaluates whether a machine's responses are indistinguishable from a human's in conversation."
    ],
    ("what is overfitting in machine learning", "machine learning me overfitting kya hota hai"): [
        "Overfitting happens when a model memorizes training noise, performing well on seen data but poorly on new data."
    ],
    ("supervised vs unsupervised learning", "supervised aur unsupervised learning me antar"): [
        "Supervised learning uses labeled data to map inputs to outputs; unsupervised finds structure in unlabeled data."
    ],



# -----------------------------
# PART 3 (New subjects, fresh)
# -----------------------------

    # Compiler Design
    ("what is lexical analysis in compiler", "compiler me lexical analysis kya hai"): [
        "Lexical analysis scans source code into tokens by grouping characters into meaningful lexemes."
    ],
    ("compiler vs interpreter", "compiler aur interpreter me kya antar hai"): [
        "A compiler translates the entire source into machine code before execution; an interpreter executes line-by-line."
    ],
    ("what is syntax analysis parsing", "syntax analysis ya parsing kya hai"): [
        "Parsing checks token sequences against grammar rules and builds a parse tree or abstract syntax tree."
    ],

    # Computer Architecture
    ("what is instruction pipelining", "instruction pipelining kya hoti hai"): [
        "Pipelining overlaps instruction stages (fetch, decode, execute, memory, write-back) to increase throughput."
    ],
    ("what is cache memory and its levels", "cache memory kya hai aur iske levels"): [
        "Cache is small, fast memory near the CPU. Levels L1, L2, L3 vary by size and speed; L1 is fastest and smallest."
    ],
    ("risc vs cisc", "risc aur cisc me kya antar hai"): [
        "RISC uses simpler, uniform instructions enabling high clock rates and pipelining; CISC uses richer instructions to reduce code size."
    ],

    # Advanced Data Structures
    ("what is a trie and where is it used", "trie kya hai aur kahaan istemal hota hai"): [
        "A trie stores strings by prefixes, enabling fast prefix queries in dictionaries, autocomplete, and IP routing."
    ],
    ("what is union find disjoint set", "union find ya disjoint set kya hota hai"): [
        "Disjoint Set supports union and find operations to manage partitioned sets, widely used in Kruskal’s MST."
    ],

    # Cybersecurity
    ("symmetric vs asymmetric cryptography", "symmetric aur asymmetric cryptography me antar"): [
        "Symmetric uses one shared key; asymmetric uses public/private key pairs for encryption and signatures."
    ],
    ("what is digital signature", "digital signature kya hota hai"): [
        "A digital signature uses asymmetric cryptography to ensure authenticity, integrity, and non-repudiation of messages."
    ],

    # Cloud Computing
    ("what is saas", "saas kya hota hai"): [
        "Software as a Service delivers applications over the internet on subscription without local installation."
    ],
    ("public cloud vs private cloud", "public cloud aur private cloud me kya antar hai"): [
        "Public cloud is shared infrastructure managed by a provider; private cloud is dedicated to a single organization."
    ],
}




time_questions = ["time", "whats the time","tell the time","time kya hua hai", "time bol", "time bata yaar", 
                  "time bol yaar", "time kya hua hai bhai", "samay kya hua hai", "samay batao", "bataye time", 
                  "abhi kya time hai", "current time kya hai", "abe time bol"]

minimize_this_window_questions = ["minimize this window","minimize the software","minimize the window",
                        "minimize this software", "minimize kar","window ko minimize kar",
                        "software ko minimize kar","please minimize window","please minimize software",
                        "reduce window","reduce software","window chhota karo","software chhota karo"]

close_all_Softwares_questions = ["close all softwares","close all windows","close all software",
                                 "sabhi windows ko close kar","sabhi software ko close kar",
                                 "sabhi software ko band kar","band kar sabhi windows","band kar sabhi softwares",
                                 "exit all windows","exit all softwares","shut all windows","shut all softwares",
                                 "terminate all softwares","terminate all windows","end all softwares",
                                 "end all windows"]

play_song_error_questions = ["play song","play a song","play gana","gana chalao", "song chalao","play songs"]

play_nasheed_questions = ["play nasheed online", "play nasheed"]

my_folder_questions = ["open my folder","my folder","gauspak folder","open gauspak folder","mera folder khol", "mera folder open kar","gauspak ka folder khol"]

open_folder_questions = ["open folder", "open local disk", "open folder named with"]

volume_up_questions = ["volume up","sound up","increase volume","increase the sound","turn up the volume",
                       "turn volume up","volume bada","sound bada","awaj bada","awaj bada bhai", "volume bada kar",
                        "sound bada kar",  "thodi volume bada",  "volume full kar", "volume high kar",
                        "awaj full kar", "awaj tez kar", "volume tez kar"]

volume_down_questions = ["volume down","down volume","decrease volume","decrease the sound","turn down the volume",
                         "lower the volume","kam kar volume","sound kam kar","sound barik kar",
                         "sound barik kar bhai","volume kam kar","volume kam kar do","thodi volume kam kar",
                         "awaj kam kar","awaj dheere kar", "awaj down kar", "volume dheere kar","volume low kar",
                         "make volume low"]

move_to_next_window_questions = ["open next window","open next software","next window","next software",
                                 "move next window", "move next software","move to next window","move to next software",
                                 "switch next window","switch next software","switch to next window","switch to next software",
                                 "go to next window","go to next software","change to next window","change to next software",
                                 "agla window open kar","agla software open kar", "next window kar", "next software kar",
                                 "dusra window open kar", "dusra software open kar"]

undo_quetions = ["undo","undo kar","pichla action wapas la","pichla step undo kar","undo last action",
                 "last step undo kar","action wapas karo","pichla kaam wapas karo","last action wapas la",
                 "undo the last command", "last command undo kar"]

redu_questions = ["redo","redo kar","phir se karo","last action redo kar","pichla action dobara karo",
                  "redo last command","last step redo kar","dobara karo", "redo the last action",
                  "redo previous step"]

press_tab_questions = ["press tab","tab daba","tab press kar","tab key dabao","press the tab key",
                       "tab key press kar","tab key daba","daba tab","tab dabao bhai","tab key dabao bhai",
                       "tab dabao yaar","press tab key now"]

press_enter_questions = ["press enter", "press enter button", "enter button", "enter dabao", "enter key press kar",
                         "enter key daba",  "press the enter key","dabao enter","enter daba bhai", 
                         "enter dabao yaar",  "hit enter","press return key", "return key press kar"]

move_left_questions = ["press left","left side","move left", "move left side"]

move_right_question = ["press right", "right side", "move right side", "move right"]

move_up_questions = ["press up", "up side","move up side","move up"]

move_down_questions = ["press down","down side","move down side","move down"]

press_home_questions = ["press home","press home button","home button"]

press_end_questions = [ "press end",  "press end button", "end button"]

press_page_up_questions = ["press page up","press page up button","page up button","page up"]

press_page_down_questions = ["press page down", "press page down button","page down button","page down"]

shutdown_questions = ["shutdown","shutdown the pc","shutdown the computer","shutdown the laptop",
                      "pc shutdown kar", "computer shutdown kar","laptop shutdown kar","system shutdown kar",
                       "turn off the pc","turn off the computer","turn off the laptop","band kar pc",
                       "band kar computer","band kar laptop","pc off kar","computer off kar","laptop off kar",
                        "turn off system","system band kar","shut down now", "immediately shutdown",
                        "abhi shutdown kar","shutdown kar mere bhai","shutdown kar bhai","shutdown kar de",
                        "shutdown kar bro", "shutdown brother"]





intents = {
    "DATE": {
        "questions": ["date", "what is date today","aaj date kya hai", "aaj ki date bol", "what is the date today", 
                       "aaj ki date batao", "tell me today's date","date batao yaar","today's date kya hai",
                        "aaj ki tareekh kya hai","tareekh batao","date kya hai",
                       "current date kya hai" ],
        "action" : current_date              
        },

    "CURRENT_DAY" : {
        "questions" : ["which day today","which day it is","which is day today","aaj din konsa hai",
                       "aaj war konsa hai","today ka day kya hai","today kaunsa din hai","aaj ka din batao",
                       "aaj kaunsa din hai","day kya hai aaj","what day is it today"],
        "action" :  current_day
    },

    "EMPTY_RECYCLE_BIN" :{
        "questions" : ["empty recycle bin", "recycle bin empty karo"],
        "action" :  empty_recycle_bin
    },

    "MINIMIZE_ALL_SOFTWARE" :{
        "questions" : ["minimize all windows","minimize all software","all minimize","minimize all",
                       "minimize all softwares","all software ko minimize kar","all software windows ko minimize kar",
                       "all windows ko minimize kar","sabhi windows ko minimize kar","sabhi software ko minimize kar",
                       "sabhi softwares ko minimize kar","har ek window minimize kar","har ek software minimize kar",
                       "all applications minimize","minimize everything"],
        "action" :  minimize_all_software
    },

    "FULLSCREEN" :{
        "questions" : ["fullscreen this window","fullscreen","fullscreen the software","fullscreen the window",
                       "fullscreen this software","make a fullscreen of this window","make fullscreen window",
                       "make it fullscreen", "put this in fullscreen","switch to fullscreen","go fullscreen",
                       "software ko full screen kar","window ko fullscreen kar","is software ko fullscreen kar",
                       "is window ko fullscreen kar","screen ko bada kar","full screen kar do"],
        "action" :  fullscreen
    },
    
    "WINDOWS_SETTINGS" :{
        "questions" : ["open settings","open windows settings","windows settings","settings open kar",
                       "settings ko open kar","settings khol","open the settings","open system settings",
                       "system settings khol","settings dikhaiye"],
        "action" :  windows_setting
    },

    "PLAY_SONG_FOLDER" :{
        "questions" : ["play music in music folder","play music","play music from music","music chalu kar",
                       "music play kar","music folder se song chalao","music folder se music play karo"],
        "action" :  play_random_music
    },

    "STOP_MUSIC" :{
        "questions" : ["stop music","music stop","music band kar", "music close kar", "gaana band kar", 
                       "gaana stop karo","music rok do"],
        "action" :  stop_music
    },

    "TAKE_SCREENSHOT" :{
        "questions" : ["take screenshot", "take this screenshot","screenshot le", "bhai screenshot le", 
                       "screenshot le bhai","screenshot le yaar", "ek screenshot le","please take screenshot",
                        "can you take screenshot","take screenshot","screenshot le","screenshot le bhai",
                        "screenshot le yaar","screenshot now","take a snap","take a snapshot","snapshot le",
                        "photo le screen ka", "screen ka photo le", "mere liye screenshot le","screenshot kar",
                        "screen capture kar","capture the screen","capture screenshot","screen shot le"],
        "action" :  screenshot
    },

    "COPY" :{
        "questions" : ["copy","copy selected","selected copy","text copy","copy kar","ye copy kar","please copy",
                       "can you copy this","copy this text", "copy the selection", "copy kar do", "abhi copy kar",
                       "isey copy kar", "copy command","copy paste karne ke liye copy kar"],
        "action" :  copy
    },

    "PASTE" :{
        "questions" : ["paste","paste selected items","selected item paste","paste kar bhai","paste kar","ye paste kar",
                       "please paste","can you paste this","paste this here","paste the text","paste kar do",
                       "abhi paste kar","idhar paste kar","paste command","control v kar","paste kar de","paste maar de"],
        "action" :  paste
    },

      "MUTE" :{
        "questions" : ["mute", "silent","mute the volume", "mute the sound","make it mute","please mute",
                       "sound mute kar","mute kar", "mute kar do", "volume mute kar", "awaj mute kar","awaj band kar",
                        "sound band kar","chup kar", "volume band kar", "kar de mute","mute mode on"],
        "action" :  mute_volume
    },

     "UNMUTE" :{
        "questions" : ["unmute", "unmute the sound","unmute the volume","sound unmute kar","volume unmute kar",
                       "please unmute","make it unmute", "awaj chalu kar", "awaj wapas la", "awaj khol",
                        "sound khol","mute hata",  "mute hata do", "mute off kar","mute khol" , "volume on kar",
                         "sound on kar","awaj on kar"],
        "action" :  unmute_volume
    },

     "SHOW_ALL_WINDOWS_IN_COMPUTER" :{
        "questions" : ["show all softwares opened","show all software opened","show all software tabs are opened",
                       "show all windows", "show all software that currently running","list all running software",
                       "list all open windows","display all softwares","display all windows",
                       "show me all running software","show me all open windows","sabhi software dikha",
                        "sabhi software show kar", "sabhi software chalu hai wo dikha","sabhi windows dikha",
                        "sabhi window show kar","jo jo software chal raha hai sab dikha",
                        "abhi kaunsa software chal raha hai dikha","sabhi khule huye software dikha"],
        "action" : show_all_windows_in_computer 
    },

    "RESIZE" :{
        "questions" : ["resize this window","resize this software","window resize kar","software resize kar",
                       "is window ka size badal","is software ka size badal", "size change kar window ka",
                        "size change kar software ka","window ko chhota bada kar","software ko chhota bada kar",
                         "window ka size adjust kar", "software ka size adjust kar","window ka size change kar",
                         "software ka size change kar","adjust window size", "adjust software size"],
        "action" : resize
    },

    "SAVE_FILE" : {
        "questions" : ["save this file","save this", "save the file", "save this one",  "save file","file save kar",
                       "ye file save kar","is file ko save kar","please save this file","please save this",
                       "file ko save kar do", "abhi save kar file","save kar do", "ye save kar do","document save kar",
                        "document save kar do","file save kar do bhai"],
        "action" : save_file
    },

    "OPEN_YOUTUBE_LIKED" : {
        "questions" : ["open youtube liked videos","youtube liked videos","open my youtube liked videos", 
                       "youtube pe liked videos khol",  "youtube liked videos show karo", 
                       "mere youtube liked videos dikha","youtube pe mere liked videos dikha", 
                       "show my youtube liked videos","liked videos open karo youtube pe", 
                       "youtube liked videos khol do"], 
        "action" : open_youtube_liked
    },

    "OPEN_YOUTUBE_HISTORY" : {
        "questions" : ["open youtube history","youtube history","open my youtube history","youtube pe history khol",
                       "show my youtube history","youtube history dikha","mere youtube history dikha",
                       "youtube pe mere dekhe hue videos dikha","youtube history open karo",
                       "history open karo youtube pe","open my watched videos on youtube", 
                       "youtube watched videos dikha","youtube pe dekhe hue videos dikha",
                       "youtube watched list dikha","youtube watched videos list dikha"],
        "action" : open_youtube_history
    },

    "OPEN_CHROME_HISTORY" : {
        "questions" : ["show chrome history", "show google chrome history","chrome history", "google chrome history",
                       "open my chrome history","chrome pe history khol","chrome history dikha", 
                       "mere chrome history dikha","google chrome history dikha","history open karo chrome pe",
                       "show my chrome history", "chrome pe mere dekhe hue pages dikha","open recently visited in chrome",
                        "chrome ke recently visited pages dikha"],
        "action" : open_chrome_history
    },
    
    "OPEN_GOOGLE_HISTORY" : {
        "questions" : ["show google history","google history","my google history","google pe history khol",
                       "show my google history","mere google history dikha","google search history dikha",
                       "google pe mere dekhe hue pages dikha", "history open karo google pe",
                       "recently visited in google", "recent google searches dikha",
                       "recently searched on google dikha"],
        "action" : open_google_history
    }, 

    "BATTERY_STATUS" : {
        "questions" : ["battery status","battery kitti hai","show battery","battery percentage",
                       "show battery percentage","battery level dikha","battery dikha do", 
                       "current battery status dikha", "battery info dikha",  "tell me battery level",
                       "how much battery is left", "battery ka percentage bata", "bata battery status", 
                       "current battery dikha do","battery kitni bachi hai"],
        "action" : battery_status
    },

    "FORCE_SHUTDOWN" :{
        "questions" : ["Force shutdown"],
        "action" : shutdown
    },

    "SYS_LOCK" :{
        "questions" : ["lock my system","lock my laptop","lock","system lock kar","laptop lock kar","lock the system",
                       "lock the laptop", "computer lock kar", "secure my system", "secure my laptop",
                       "system secure kar", "laptop secure kar","lock now",  "abhi lock kar system",
                       "abhi lock kar laptop"],
        "action" : sys_lock
    },

    "RESTART" :{
        "questions" : ["restart my system","restart my laptop","restart","system restart kar","laptop restart kar",
                       "restart the system", "restart the laptop","computer restart kar","reboot my system",
                       "reboot my laptop", "system reboot kar", "laptop reboot kar", "restart now",
                        "abhi restart kar system", "abhi restart kar laptop","bhai system ko lock kar",
                        "lock the system", "lock kar mere bhai", "lock kar de bhai", "lock kar bhai" ],
        "action" : restart
    }, 

    "CLOSE_CURRENT_WINDOW" :{
        "questions" : ["close window","close this software","close software", "close", "window band kar",
                      "software band kar", "close the window","close the software","is window ko band kar",
                        "is software ko band kar",  "abhi close kar window", "abhi close kar software",
                        "window close kar do",  "software close kar do",  "band kar do window", "band kar do software"
                         "close kar do"],
        "action" : close_current_window
    }, 

    "WIFI_ON" :{
        "questions" : ["wifi on","enable wifi","turn on wifi","wifi chalu kar", "wifi on kar", "turn wifi on",
                       "please enable wifi","wifi enable kar", "internet on kar", "wifi start kar","chalu kar wifi",
                        "switch on wifi", "activate wifi","enable wireless connection"],
        "action" : wifi_on
    },

    "WIFI_OFF":{
        "questions" : ["wifi off", "disable wifi", "turn off wifi", "wifi band kar","wifi off kar", "turn wifi off",
                       "please disable wifi", "wifi disable kar",  "internet off kar", "wifi stop kar","band kar wifi",
                        "switch off wifi", "deactivate wifi", "disable wireless connection"],
        "action": wifi_off
    }, 

    "BLUTOOTH_ON":{
        "questions" : ["bluetooth on","enable bluetooth","turn on bluetooth", 
                       "bluetooth chalu kar", "bluetooth on kar", "turn bluetooth on", "please enable bluetooth",
                         "bluetooth enable kar", "wireless bluetooth on kar", "bluetooth start kar", 
                         "chalu kar bluetooth", "switch on bluetooth", "activate bluetooth", 
                         "enable wireless bluetooth"],
        "action": bluetooth_on
    }, 

    "BLUTOOTH_OFF":{
        "questions" : ["bluetooth off","disable bluetooth", "turn off bluetooth" ],
        "action": bluetooth_off
    }, 


    
}


