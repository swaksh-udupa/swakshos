#Imports
import math
import time
import pytz
import random
import requests
import wikipedia
import numpy as np
import matplotlib.pyplot as plt
from sympy import *
from datetime import date
from datetime import datetime
from matplotlib import pyplot as plt
from matplotlib import image as mpimg
#Code Begins
#Dictionary for random words
word_dict = {
    'tomato': 1,
    'banana': 2,
    'beverage': 3,
    'computer': 4,
    'chair': 5,
    'glasses': 6,
    'addition': 7,
    'entitlement': 8,
    'infinite': 9,
    'emergency': 10,
    'contain': 11,
    'reduce': 12,
    'concede': 13,
    'sickness': 14,
    'cunning': 15,
    'gutter': 16,
    'sticky': 17,
    'unfortunate': 18,
    'ecstacy': 19,
    'consciousness': 20,
    'contradiction': 21,
    'stroll': 22,
    'priority': 23,
    'dedicate': 24,
    'sketch': 25,
    'shout': 26,
    'realism': 27,
    'throat': 28,
    'foreigner': 29,
    'control': 30,
    'delay': 31,
    'theater': 32,
    'arrangement': 33,
    'notorious': 34,
    'prison': 35,
    'momentum': 36,
    'anxiety': 37,
    'safari': 38,
    'combination': 39,
    'compensation': 40,
    'pleasure': 41,
    'deficit': 42,
    'breakfast': 43,
    'decade': 44,
    'research': 45,
    'champion': 46,
    'bishop': 47,
    'abridge': 48,
    'horoscope': 49,
    'inflation': 50,
    'argument': 51,
    'fisherman': 52,
    'identification': 53,
    'expression': 54,
    'reporter': 55,
    'economist': 56,
    'steward': 57,
    'traffic': 58,
    'efflux': 59,
    'transform': 60,
    'illness': 61,
    'simplicity': 62,
    'liability': 63,
    'rhetoric': 64,
    'scheme': 65,
    'policy': 66,
    'chocolate': 67,
    'suburb': 68,
    'underline': 69,
    'personal': 70,
    'deprivation': 71,
    'verdict': 72,
    'notice': 73,
    'agreement': 74,
    'speculate': 75,
    'develop': 76,
    'productive': 77,
    'dimension': 78,
    'particular': 79,
    'forecast': 80,
    'precede': 81,
    'retirement': 82,
    'radiation': 83,
    'infection': 84,
    'galaxy': 85,
    'concede': 86,
    'identity': 87,
    'motorcycle': 88,
    'reception': 89,
    'shoulder': 90,
    'birthday': 91,
    'silence': 92,
    'condition': 93,
    'empirical': 94,
    'pedestrian': 95,
    'remember': 96,
    'museum': 97,
    'curriculum': 98,
    'omission': 99,
    'deport': 100,
    'finance': 101,
    'parking': 102,
    'fitness': 103,
    'teacher': 104,
    'gradient': 105,
    'integration': 106,
    'overwhelm': 107,
    'subject': 108,
    'tournament': 109,
    'sympathetic': 110,
    'company': 111,
    'genuine': 112,
    'evaluate': 113,
    'exaggerate': 114,
    'wealth': 115,
    'holiday': 116,
    'sensation': 117,
    'facade': 118,
    'cylinder': 119,
    'legislation': 120,
    'nationalist': 121,
    'particular': 122,
    'reproduce': 123,
    'dictionary': 124,
    'advertising': 125,
    'volume': 126,
    'dynamic': 127,
    'wilderness': 128,
    'infrastructure': 129,
    'advance': 130,
    'coffee': 131,
    'execute': 132,
    'difficult': 133,
    'despise': 134,
    'technology': 135,
    'opinion': 136,
    'prevalance': 137,
    'recognize': 138,
    'sector': 139,
    'password': 140,
    'automatic': 141,
    'waterfall': 142,
    'discipline': 143,
    'adoption': 144,
    'vegetation': 145,
    'interference': 146,
    'discreet': 147,
    'office': 148,
    'continuation': 149,
    'convenience': 150,
    'lawyer': 151,
    'censorship': 152,
    'exhibition': 153,
    'strikebreaker': 154,
    'ignorance': 155,
    'trustee': 156,
    'authority': 157,
    'reliance': 158,
    'climate': 159,
    'talkative': 160,
    'abridge': 161,
    'possession': 162,
    'orientation': 163,
    'artificial': 164,
    'academy': 165,
    'shareholder': 166,
    'wrist': 167,
    'kettle': 168,
    'deposit': 169,
    'explicit': 170,
    'assessment': 171,
    'entertain': 172,
    'potential': 173,
    'approve': 174,
    'occupy': 175,
    'implement': 176,
    'halcyon': 177,
    'edamame': 178,
    'pastor': 179,
    'keyboard': 180,
    'destructive': 181,
    'parachute': 182,
    'strength': 183,
    'vegetation': 184,
    'circulation': 185,
    'connection': 186,
    'section': 187,
    'session': 188,
    'governor': 189,
    'plaster': 190,
    'battery': 191,
    'veteran': 192,
    'professor': 193,
    'asylum': 194,
    'deteriorate': 195,
    'broken': 196,
    'defendant': 197,
    'elegant': 198,
    'vessel': 199,
    'lifestyle': 200,
    'thought': 201,
    'village': 202,
    'sequence': 203,
    'cotton': 204,
    'shortage': 205,
    'permanent': 206,
    'ceiling': 207,
    'withdrawal': 208,
    'deposit': 209,
    'currency': 210,
    'donation': 211,
    'inhabitant': 212,
    'electronics': 213,
    'majority': 214,
    'squiggle': 215,
    'pumpkin': 216,
    'preoccupation': 217,
    'evaluate': 218,
    'memorandum': 219,
    'inteference': 220,
    'understanding': 221,
    'thoughtful': 222,
    'scramble': 223,
    'practical': 224,
    'supplementary': 225,
    'butterfly': 226,
    'background': 227,
    'congruent': 228,
    'eavesdrop': 229,
    'cathedral': 230,
    'challenge': 231,
    'junior': 232,
    'contempt': 233,
    'knowledge': 234,
    'notice': 235,
    'tactic': 236,
    'chimpanzee': 237,
    'classify': 238,
    'pottery': 239,
    'global': 240,
    'cooperation': 241,
    'necklace': 242,
    'temptation': 243,
    'microphone': 244,
    'apology': 245,
    'confront': 246,
    'parking': 247,
    'redeem': 248,
    'expect': 249,
    'thoughtful': 250,
    'satisfaction': 251,
    'church': 252,
    'peasant': 253,
    'original': 254,
    'profound': 255,
    'circumstance': 256,
    'command': 257,
    'admission': 258,
    'spring': 259,
    'policeman': 260,
    'attachment': 261,
    'philosophy': 262,
    'gradient': 263,
    'jungle': 264,
    'category': 265,
    'preoccupation': 266,
    'criticism': 267,
    'reward': 268,
    'technology': 269,
    'patience': 270,
    'passage': 271,
    'campus': 272,
    'application': 273,
    'university': 274,
    'aloof': 275,
    'walkway': 276,
    'sidewalk': 277,
    'fingerprint': 278,
    'numeric': 279,
    'wristwatch': 280,
    'turning': 281,
    'bookmark': 282,
    'committee': 283,
    'improvement': 284,
    'classroom': 285,
    'classical': 286,
    'charger': 287,
    'poster': 288,
    'trapezoid': 289,
    'randomness': 290,
    'sharpen': 291,
    'cooking': 292,
    'searching': 293,
    'utensils': 294,
    'blender': 295,
    'fryer': 296,
    'microwave': 297,
    'refridgeration': 298,
    'garage': 299,
    'tools': 300,
    'abashed': 301,
    'understandable': 302,
    'wondering': 303,
    'amusement': 304,
    'quotations': 305,
    'doorknob': 306,
    'philtrum': 307,
    'edamame': 308,
    'acetaminophen': 309,
    'saucers': 310,
    'jurassic': 311,
    'paleontology': 312,
    'dinosaurs': 313,
    'website': 314,
    'hundreds': 315,
    'starry': 316,
    'reload': 317,
    'reboot': 318,
    'repower': 319,
    'restart': 320,
    'reinstate': 321,
    'reinstall': 322,
    'relearn': 323,
    'research': 324,
    'rediscover': 325,
    'relocate': 326,
    'renew': 327,
    'review': 328,
    'reiterate': 329,
    'restate': 330,
    'performance': 331,
    'doubtful': 332,
    'imperfection': 333,
    'indifference': 334,
    'thousands': 335,
    'zipper': 336,
    'period': 337,
    'sentence': 338,
    'gears': 339,
    'ampersand': 340,
    'dollar': 341,
    'exclaim': 342,
    'starlight': 343,
    'parenthesis': 344,
    'shifted': 345,
    'infinite': 346,
    'projects': 347,
    'office': 348,
    'humorous': 349,
    'notebook': 350,
    'semicolon': 351,
    'center': 352,
    'plastic': 353,
    'paper': 354,
    'inbox': 355,
    'waterhole': 356,
    'dividend': 357,
    'quotient': 358,
    'useful': 359,
    'impulse': 360,
    'conquer': 361,
    'obtainable': 362,
    'sharp': 363,
    'graphite': 364,
    'vague': 365,
    'creature': 366,
    'tremble': 367,
    'volcano': 368,
    'endorse': 369,
    'optimal': 370,
    'guide': 371,
    'auspicious': 372,
    'convict': 373,
    'manager': 374,
    'celery': 375,
    'control': 376,
    'zephyr': 377,
    'puzzled': 378,
    'nutritious': 379,
    'resonant': 380,
    'territory': 381,
    'accidental': 382,
    'erect': 383,
    'luxuriant': 384,
    'grade': 385,
    'compel': 386,
    'questionable': 387,
    'redundant': 388,
    'bottle': 389,
    'magenta': 390,
    'general': 391,
    'succeed': 392,
    'glossy': 393,
    'conscious': 394,
    'sophisticated': 395,
    'prerequisite': 396,
    'reverse': 397,
    'treasure': 398,
    'accessible': 399,
    'enlarge': 400,
    'distribute': 401,
    'idealize': 402,
    'smartwatch': 403,
    'recognition': 404,
    'resume': 405,
    'punctuation': 406,
    'files': 407,
    'folder': 408,
    'portfolio': 409,
    'desktop': 410,
    'download': 411,
    'bracket': 412,
    'print': 413,
    'spider': 414,
    'halloween': 415,
    'carrot': 416,
    'pineapple': 417,
    'avocado': 418,
    'motorcycle': 419,
    'papaya': 420,
    'jackfruit': 421,
    'motorist': 422,
    'sandbox': 423,
    'scientific': 424,
    'percentage': 425,
    }
#Password
password = 'Password123!'
x = 0
password_attempts = 0
print('Welcome to Swaksh OS')
#Infinite while loop, operating system starts here
while x == 0 and password_attempts != 3:
    password_input = input('Enter password: ')
    if password_input == password:
        while x == 0:
            #Input - User chooses application
            application = input('What application would you like to use?: ')
            if application == 'Calculator':
                #Calculator
                cal_cont = 0
                while cal_cont == 0:
                    trig_or_arith = input('What type of operation (Trigonometric or Arithmetic)?: ')
                    if trig_or_arith == 'Arithmetic':
                        #Arithmetic functions
                        operation = input('What operation to use?: ')
                        if operation == 'Add':
                            #Add 
                            num_of_addends2 = int(input('How many addends?: '))
                            def add(num_of_addends):
                                add_total = 0
                                for i in range(num_of_addends):
                                    addend = float(input('Addend ' + str(i+1) + ': '))
                                    add_total = add_total + addend
                                print('Sum: ' + str(add_total))
                            add(num_of_addends2)
                        elif operation == 'Subtract':
                            #Subtract 
                            num_of_subtrahends2 = int(input('How many subtrahends?: '))
                            def subtract(num_of_subtrahends):
                                sub_total = 0
                                for i in range(num_of_subtrahends):
                                    subtrahend = float(input('Subtrahend ' + str(i+1) + ': '))
                                    if i == 0:
                                        sub_total = sub_total + subtrahend
                                    else:
                                        sub_total = sub_total - subtrahend
                                print('Minuend: ' + str(sub_total))
                            subtract(num_of_subtrahends2)
                        elif operation == 'Divide':
                            #Divide 
                            def divide():
                                dividend1 = int(input('Dividend 1: '))
                                dividend2 = int(input('Dividend 2: '))
                                quotient = dividend1 / dividend2
                                print('Quotient: ' + str(quotient))
                            divide()
                        elif operation == 'Multiply':
                            #Multiply 
                            num_of_factors2 = int(input('How many factors?: '))
                            def multiply(num_of_factors):
                                mult_total = 1
                                for i in range(num_of_factors):
                                    factor = float(input('Factor ' + str(i+1) + ': '))
                                    mult_total = mult_total * factor
                                print('Product: ' + str(mult_total))
                            multiply(num_of_factors2)
                        elif operation == 'Square Root':
                            #Square Root 
                            sqrt_number = float(input('Number to find square root of: '))
                            sqrt_number = math.sqrt(sqrt_number)
                            print('Square root: ' + str(sqrt_number))
                        elif operation == 'Absolute Value':
                            #Absolute value
                            abs_number = float(input('Number to find absolute value of: '))
                            abs_number = abs(abs_number)
                            print('Absolute value: ' + str(abs_number))
                        else:
                            print('Invalid arithmetic operation.')
                    elif trig_or_arith == 'Trigonometric':
                        #Trig functions
                        #Note: many trig operations only work with data science (numpy) or mpmath/sympy
                        #Basic trig functions work with math module
                        operation = input('What operation to use?: ')
                        if operation == 'Sine':
                            #Sine (sin)
                            sin_number = float(input('Number to find sine of: '))
                            sin_number = math.sin(sin_number)
                            print('Sine: ' + str(sin_number))
                        elif operation == 'Cosine':
                            #Cosine (cos)
                            cos_number = float(input('Number to find cosine of: '))
                            cos_number = math.cos(cos_number)
                            print('Cosine: ' + str(cos_number))
                        elif operation == 'Tangent':
                            #Tangent (tan)
                            tan_number = float(input('Number to find tangent of: '))
                            tan_number = math.tan(tan_number)
                            print('Tangent: ' + str(tan_number))
                        elif operation == 'Cosecant':
                            #Cosecant (csc)
                            csc_number = float(input('Number to find cosecant of: '))
                            csc_number = math.sin(csc_number)
                            csc_number = 1 / csc_number
                            print('Cosecant: ' + str(csc_number))
                        elif operation == 'Secant':
                            #Secant (sec)
                            sec_number = float(input('Number to find secant of: '))
                            sec_number = math.cos(sec_number)
                            sec_number = 1 / sec_number
                            print('Secant: ' + str(sec_number))
                        elif operation == 'Cotangent':
                            #Cotangent (cot)
                            cot_number = float(input('Number to find cotangent of: '))
                            cot_number = math.tan(cot_number)
                            cot_number = 1 / cot_number
                            print('Cotangent: ' + str(cot_number))
                        elif operation == 'Inverse Sine' or operation == 'Arc Sine':
                            #Inverse sine
                            isin_number = float(input('Number to find inverse sine of: '))
                            isin_number = np.arcsin(isin_number)
                            print('Inverse sine / Arc sine: ' + str(isin_number))
                        elif operation == 'Inverse Cosine' or operation == 'Arc Cosine':
                            #Inverse cosine
                            icos_number = float(input('Number to find inverse cosine of: '))
                            icos_number = np.arccos(icos_number)
                            print('Inverse cosine / Arc cosine: ' + str(icos_number))
                        elif operation == 'Inverse Tangent' or operation == 'Arc Tangent':
                            #Inverse tangent
                            itan_number = float(input('Number to find inverse tangent of: '))
                            itan_number = np.arctan(itan_number)
                            print('Inverse tangent / Arc tangent: ' + str(itan_number))
                        elif operation == 'Inverse Cosecant':
                            icsc_number = float(input('Number to find inverse cosecant of: '))
                            icsc_number = simplify(acsc(icsc_number))
                            print('Inverse cosecant / Arc cosecant: ' + str(icsc_number))
                        elif operation == 'Inverse Secant':
                            isec_number = float(input('Number to find inverse secant of: '))
                            isec_number = simplify(asec(isec_number))
                            print('Inverse secant / Arc secant: ' + str(isec_number))
                        elif operation == 'Inverse Cotangent':
                            icot_number = float(input('Number to find inverse cotangent of: '))
                            icot_number = simplify(acot(icot_number))
                            print('Inverse cotangent / Arc cotangent: ' + str(icot_number))
                        else:     
                            print('Invalid trigonometric operation.')
                    else:
                        print('Invalid type of operation.')
                    cal_again = input('Would you like to use the calculator again?: ')
                    if cal_again == 'Yes':
                        cal_cont = 0
                    elif cal_again == 'No':
                        cal_cont = 1
                    else:
                        print('Invalid input.')
            elif application == 'Notepad':
                #Notepad
                notepad_input = input('When done, press ENTER: ') #+ str(notepad))
            elif application == 'Binary':
                bin_input = input('Would you like to convert to binary or obtain base 10 value?: ')
                if bin_input == 'Binary':
                    binary_input = int(input('Base 10 number to convert to binary: '))
                    binary_input = bin(binary_input)
                    print('Binary form: ' + str(binary_input))
                elif bin_input == 'Base 10':
                    print()
                else:
                    print('Invalid input.')
            elif application == 'Wikipedia':
                wiki_input = input('What Wikipedia page would you like to access?: ')
                wiki_val = wikipedia.page(wiki_input)
                print(wiki_val.summary)
            elif application == 'Formulas':
                #Formulas
                class Formulas:
                    def __init__(self):
                        self.circleArea = 'A=πr²'
                        self.squareArea = 'A=bh'
                        self.rectArea = 'A=bh'
                        self.ellipseArea = 'A=πab'
                        self.triangleArea = 'A=½bh'
                        self.kiteArea = 'A=½pq'
                        self.regPolyArea = 'A=½aP'
                        self.trapezoidArea = 'A=½h(b₁+b)₂'
                        self.cylinderVol = 'V=πr²h'
                        self.sphereVol = 'V=⁴⁄₃πr³'
                        self.circleCirc = 'C=2πr'
                    def circleArea(self):
                        radius = float(input('Enter the radius: '))
                        fin_cir_area = (radius * radius) * math.pi
                        print('A=' + str(fin_cir_area))
                formula = input('What formula do you need?: ')
                for_class = Formulas()
                if formula == 'Circle Area':
                    print('Formula: ' + str(for_class.circleArea))
                    for_class.circleArea()
                elif formula == 'Square Area':
                    print('Formula: ' + str(for_class.squareArea))
                elif formula == 'Rectangle Area':
                    print('Formula: ' + str(for_class.rectArea))
                elif formula == 'Ellipse Area':
                    print('Formula: ' + str(for_class.ellipseArea))
                elif formula == 'Triangle Area':
                    print('Formula: ' + str(for_class.triangleArea))
                elif formula == 'Kite Area':
                    print('Formula: ' + str(for_class.kiteArea))
                elif formula == 'Regular Polygon Area':
                    print('Formula: ' + str(for_class.regPolyArea))
                elif formula == 'Trapezoid Area':
                    print('Formula: ' + str(for_class.trapezoidArea))
                elif formula == 'Cylinder Volume':
                    print('Formula: ' + str(for_class.cylinderVol))
                elif formula == 'Sphere Volume':
                    print('Formula: ' + str(for_class.sphereVol))
                elif formula == 'Circle Circumference':
                    print('Formula: ' + str(for_class.circleCirc))
                else:
                    print('Formula not found.')
            elif application == 'Pi':
                #Pi
                print('First hundred digits of pi: ')
                print('3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679')
            elif application == 'Rick Astley':
                #Rickroll
                ra_val = 0
                while ra_val == 0:
                    print('YOU HAVE BEEN RICKROLLED.')
            elif application == 'Chatbot':
                #Chatbot
                print('Hello! I\'m the Swaksh OS Chatbot! Please note that I am still being worked on, so I may not have answers to some questions.')
                print('When you want to end the conversation, type END.')
                chbt_val = 0
                while chbt_val == 0:
                    chbt_input = input('Enter what you would like to say: ')
                    if chbt_input == 'Hello':
                        print('Hi! How are you?')
                    elif chbt_input == 'END':
                        break
                    elif chbt_input == 'How are you?':
                        print('I\'m doing well, thank you for asking!')
            elif application == 'Time':
                #Time
                time_zone = input('UTC or Specific Time?: ')
                if time_zone == 'UTC':
                    curr_time = time.localtime()
                    current_time = time.strftime('%H:%M:%S', curr_time)
                    print('UTC (Greenwich Mean) Time: ' + str(current_time))
                elif time_zone == 'Specific Time':
                    try:
                        print('Please note that some cities are not supported in this worldwide timezone calculator.')
                        specific_time_zone = input('What city do you want the timezone for?: ')
                        region_time_zone = input('What region is the city in?: ')
                        sp_tz = region_time_zone + '/' + specific_time_zone
                        timezone = pytz.timezone(sp_tz)
                        tz = datetime.now(timezone)
                        print(str(timezone) + ' Time:', str(tz.strftime('%H:%M:%S')))
                    except pytz.exceptions.UnknownTimeZoneError:
                        print('City/region invalid or unsupported.')
            elif application == 'Date':
                #Date
                today = date.today()
                fin_date = today.strftime('%B %d, %Y')
                print('Today\'s Date (UTC): ' + str(fin_date))
            elif application == 'Python':
                #Python
                py_input = input('Enter code: ')
                print('Output: ', end='')
                try:
                    exec(py_input)
                except:
                    print('Error')
            elif application == 'About':
                #About OS
                print('Swaksh OS is an operating system founded by Swaksh Udupa in 2023.')
                print('Your system is currently running on version 1.9.')
            elif application == 'Invalid Application': 
                #Infinite loop 
                invalid = ''
                while invalid == '':
                    print('abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyzabcdefghijk')
            elif application == 'Encoder/Decoder':
                #Encoders and Decoders
                enc_dec = input('Encoder/Decoder?: ')
                if enc_dec == 'Encoder':
                    #Encoder
                    print('Encoder tool is still being worked on. We apologize for the inconvenience.')
                elif enc_dec == 'Decoder':
                    #Decoder
                    print('Decoder tool is still being worked on. We apologize for the inconvenience.')
                else:
                    print('Invalid input.')
            elif application == 'Custom/Metric Converter':
                cm_input = input('Custom to Metric, Custom to Custom, or Metric to Metric?: ')
                if cm_input == 'Custom to Metric':
                    #Custom to Metric Converter
                    class CustomToMetric:
                        def __init__(self):
                            self.in_to_cm = 2.54
                elif cm_input == 'Custom to Custom':
                    #Custom to Custom Converter
                    class CustomToCustom:
                        def __init__(self):
                            self.in_to_ft = 0.8333333333
                            self.ft_to_in = 12
                elif cm_input == 'Metric to Metric':
                    #Metric to Metric Converter
                    class MetricToMetric:
                        def __init__(self):
                            self.cm_to_m = 0.01
                            self.m_to_cm = 100
                else:
                    print('Invalid input.')
            elif application == 'Games':
                #Games
                game = input('What game would you like to play?: ')
                if game == 'Counting Game':
                    #Counting Game
                    cg_play_again = 0
                    while cg_play_again == 0:
                        print('Type the numbers in order, start with 1.')
                        fin_num = 100
                        for i in range(fin_num):
                            i += 1
                            number = int(input('Number: '))
                            if number == 100:
                                print('Congratulations! You won the game!')
                                break
                            elif number == i:
                                continue
                            else:
                                print('Wrong number. Game over.')
                                break
                        cg_again = input('Would you like to play again?: ')
                        if cg_again == 'Yes':
                            cg_play_again = 0
                        elif cg_again == 'No':
                            cg_play_again = 1
                        else:
                            print('Invalid input.')
                elif game == 'Guess The Number':
                    #Guess The Number
                    ng_play_again = 0
                    while ng_play_again == 0:
                        print('Guess the number between 1 and 100.')
                        ng_number = random.randint(1, 100)
                        ng_guess = 0
                        ng_count = 0
                        while ng_guess == 0 and ng_count != 7:
                            ng_count += 1
                            ng_input = int(input('Guess ' + str(ng_count) + ': '))
                            if ng_input == ng_number:
                                print('Congratulations! You guessed the number!')
                                ng_guess = 1
                                ng_count = 0
                            elif ng_input > ng_number:
                                print('Too high. Try again.')
                            elif ng_input < ng_number:
                                print('Too low. Try again.')
                            else:
                                print('Invalid input.')
                        if ng_count == 7:
                            print('You ran out of guesses. Game over.')
                            print('The number was ' + str(ng_number) + '.')
                        ng_again = input('Would you like to play again?: ')
                        if ng_again == 'Yes':
                            ng_play_again = 0
                        elif ng_again == 'No':
                            ng_play_again = 1
                        else:
                            print('Invalid input.')
                elif game == 'Rock Paper Scissors':
                    #Rock Paper Scissors
                    rps_val = 0
                    while rps_val == 0:
                        rps_list = ['Rock',
                                    'Paper',
                                    'Scissors']
                        rps_input = input('Rock, Paper, or Scissors?: ')
                        rps_random = random.choice(rps_list)
                        if rps_input == 'Rock':
                            if rps_random == 'Rock':
                                print('Draw.')
                            elif rps_random == 'Paper':
                                print('You lose. Good luck next time!.')
                            elif rps_random == 'Scissors':
                                print('Congratulations! You win!')
                        elif rps_input == 'Paper':
                            if rps_random == 'Rock':
                                print('Congratulations! You win!')
                            elif rps_random == 'Paper':
                                print('Draw.')
                            elif rps_random == 'Scissors':
                                print('You lose. Good luck next time!')
                        elif rps_input == 'Scissors':
                            if rps_random == 'Rock':
                                print('You lose. Good luck next time!')
                            elif rps_random == 'Paper':
                                print('Congratulations! You win!')
                            elif rps_random == 'Scissors':
                                print('Draw.')
                        else:
                            print('That\'s not a valid input.')
                        rps_again = input('Would you like to play again?: ')
                        if rps_again == 'Yes':
                            rps_val = 0
                        elif rps_again == 'No':
                            rps_val = 1
                        else:
                            print('Invalid input.')
                elif game == 'Logo Guessing Game':
                    #Logo Guessing Game
                    lg_play_again = 0
                    while lg_play_again == 0:
                        twitter = mpimg.imread('twitter.jpg')
                        plt.imshow(twitter)
                        plt.show()
                        plt.close()
                        lg_again = input('Would you like to play again?: ')
                        if lg_again == 'Yes':
                            lg_play_again = 0
                        elif lg_again == 'No':
                            lg_play_again = 1
                        else:
                            print('Invalid input.')
                elif game == 'Math Games':
                    #Math Games
                    mg_game = input('What math game would you like to play?: ')
                    if mg_game == 'Addition Game':
                        #Addition Game
                        adg_play_again = 0
                        while adg_play_again == 0:
                            adg_x = 0
                            while adg_x == 0:
                                adg_num_one = random.randint(-51, 501)
                                adg_num_two = random.randint(-51, 501)
                                adg_sum = adg_num_one + adg_num_two
                                adg_input = int(input(str(adg_num_one) + ' + ' + str(adg_num_two) + '?: '))
                                if adg_input == adg_sum:
                                    print('That answer was correct!')
                                else:
                                    print('That answer was incorrect. Game over.')
                                    adg_x = 1
                            adg_again = input('Would you like to play again?: ')
                            if adg_again == 'Yes':
                                adg_play_again = 0
                            elif adg_again == 'No':
                                adg_play_again = 1
                            else:
                                print('Invalid input.')
                    elif mg_game == 'Subtraction Game':
                        #Subtraction Game
                        sbt_play_again = 0
                        while sbt_play_again == 0:
                            sbt_x = 0
                            while sbt_x == 0:
                                sbt_num_one = random.randint(-51, 501)
                                sbt_num_two = random.randint(-51, 501)
                                sbt_subhend = sbt_num_one - sbt_num_two
                                sbt_input = int(input(str(sbt_num_one) + ' - ' + str(sbt_num_two) + '?: '))
                                if sbt_input == sbt_subhend:
                                    print('That answer was correct!')
                                else:
                                    print('That answer was incorrect. Game over.')
                                    sbt_x = 1
                            sbt_again = input('Would you like to play again?: ')
                            if sbt_again == 'Yes':
                                sbt_play_again = 0
                            elif sbt_again == 'No':
                                sbt_play_again = 1
                            else:
                                print('Invalid input.')
                    elif mg_game == 'Multiplication Game':
                        #Multiplication Game
                        mlt_play_again = 0
                        while mlt_play_again == 0:
                            mlt_x = 0
                            while mlt_x == 0:
                                mlt_num_one = random.randint(-100, 99)
                                mlt_num_two = random.randint(-100, 99)
                                mlt_product = mlt_num_one * mlt_num_two
                                mlt_input = int(input(str(mlt_num_one) + ' * ' + str(mlt_num_two) + '?: '))
                                if mlt_input == mlt_product:
                                    print('That answer was correct!')
                                else:
                                    print('That answer was incorrect. Game over.')
                                    mlt_x = 1
                            mlt_again = input('Would you like to play again?: ')
                            if mlt_again == 'Yes':
                                mlt_play_again = 0
                            elif mlt_again == 'No':
                                mlt_play_again = 1
                            else:
                                print('Invalid input.')
                    elif mg_game == 'Square Root Game':
                        #Square root game
                        sqt_play_again = 0
                        while sqt_play_again == 0:
                            sqt_x = 0
                            while sqt_x == 0:
                                sqt_random_list = [1, 4, 9,
                                16, 25, 36, 49, 64, 81, 100, 
                                121, 144, 169, 196, 225, 256, 
                                289, 324, 361, 400, 441, 484,
                                529, 576, 625, 676, 729, 784,
                                841, 900, 961, 1024, 1089, 1156,
                                1225, 1296, 1369, 1444, 1521,
                                1600, 1681, 1764, 1849, 1936,
                                2025, 2116, 2209, 2304, 2401,
                                2500, 2601, 2704, 2809, 2916,
                                3025, 3136, 3249, 3364, 3481,
                                3600, 3721, 3844, 3969, 4096,
                                4225, 4356, 4489, 4624, 4761,
                                4900, 5041, 5184, 5329, 5476,
                                5625]
                                sqt_random_number = random.choice(sqt_random_list)
                                sqt_sqt = math.sqrt(sqt_random_number)
                                sqt_input = int(input('√' + str(sqt_random_number) + '?: '))
                                if sqt_input == sqt_sqt:
                                    print('That answer was correct!')
                                else:
                                    print('That answer was incorrect. Game over.')
                                    sqt_x = 1
                            sqt_again = input('Would you like to play again?: ')
                            if sqt_again == 'Yes':
                                sqt_play_again = 0
                            elif sqt_again == 'No':
                                sqt_play_again = 1
                            else:
                                print('Invalid input.')
                    else:
                        print('Requested math game is unavailable.')
                elif game == 'Spelling Game':
                    #Spelling Game
                    sp_play_again = 0
                    while sp_play_again == 0:
                        sp_x = 0
                        while sp_x == 0:
                            sp_random_dict = key = random.choice(list(word_dict.items()))
                            sp_random_dict = str(sp_random_dict)
                            sp_total = ''
                            for i in sp_random_dict:
                                if i == '(' or i == ')':
                                    sp_total = sp_total
                                elif i == ',' or i == '\'':
                                    sp_total = sp_total
                                elif i == '1' or i == '2' or i == '3' or i == '4' or i == '5':
                                    sp_total = sp_total
                                elif i == '6' or i == '7' or i == '8' or i == '9' or i == '0':
                                    sp_total = sp_total
                                elif i == ' ':
                                    sp_total = sp_total
                                else:
                                    sp_total = sp_total + i
                            print('Spell: ' + str(sp_total))
                            sp_input = input('Input: ')
                            if sp_input == sp_total:
                                print('That answer was correct!')
                            else:
                                print('That answer was incorrect.')
                                sp_x = 1
                        print('Game over.')
                        sp_again = input('Would you like to play again?: ')
                        if sp_again == 'Yes':
                            sp_play_again = 0
                        elif sp_again == 'No':
                            sp_play_again = 1
                        else:
                            print('Invalid input.')
                elif game == 'Guess The Word':
                    #Guess the word
                    hm_play_again = 0
                    while hm_play_again == 0:
                        random_dict = key = random.choice(list(word_dict.items()))
                        random_dict = str(random_dict)
                        hm_total_fl = ''
                        for i in random_dict:
                            if i == '\'':
                                hm_total_fl = hm_total_fl
                            elif i == ')' or i == '(':
                                hm_total_fl = hm_total_fl
                            elif i == ',':
                                hm_total_fl = hm_total_fl
                                break
                            else:
                                hm_total_fl = hm_total_fl + i
                        hm_output = ''
                        hm_list = []
                        for i in hm_total_fl:
                            hm_output = hm_output + '_ '
                        print(hm_output)
                        hm_attempts = 0
                        hm_guess_count = 0
                        hm_end_game = 0
                        while hm_attempts != 5 and hm_end_game == 0:
                            hm_guess_count += 1
                            hm_guess = input('Guess ' + str(hm_guess_count) + ': ')
                            if len(hm_guess) > 1:
                                print('Invalid guess.')
                                hm_attempts += 1
                            elif hm_guess in hm_total_fl:
                                print('That letter is in the word!')
                                hm_two_output = ''
                                hm_list.append(str(hm_guess))
                                for i in hm_total_fl:
                                    if i in hm_list:
                                        hm_two_output = hm_two_output + i + ' '
                                    else:
                                        hm_two_output = hm_two_output + '_ '
                                print(hm_two_output)
                                hm_three_output = ''
                                for i in hm_two_output:
                                    if i == ' ':
                                        hm_three_output = hm_three_output
                                    else:
                                        hm_three_output = hm_three_output + i
                                if hm_three_output == hm_total_fl:
                                    hm_end_game += 1
                                    print('You won the game!')
                            else:
                                print('That letter is not in the word.')
                                hm_attempts += 1
                        if hm_attempts == 5:
                            print('Too many incorrect attempts. Game over.')
                            print('The word was ' + str(hm_total_fl) + '.')
                        hm_again = input('Would you like to play again?: ')
                        if hm_again == 'Yes':
                            hm_play_again = 0
                        elif hm_again == 'No':
                            hm_play_again = 1
                        else:
                            print('Invalid input.')
                else:
                    print('Requested game is unavailable.')
            elif application == 'Coin Toss':
                #Coin toss
                ct_list = ['Heads', 'Tails']
                ct_play_again = 0
                while ct_play_again == 0:
                    ct_random = random.choice(ct_list)
                    print('The flip is: ' + str(ct_random))
                    ct_again = input('Would you like to flip again?: ')
                    if ct_again == 'Yes':
                        ct_play_again = 0
                    elif ct_again == 'No':
                        ct_play_again = 1
                    else:
                        print('Invalid input.')
            elif application == 'Dice Roll':
                #Dice roll
                dr_play_again = 0
                while dr_play_again == 0:
                    dr_random = random.randint(1, 6)
                    print('The roll is: ' + str(dr_random))
                    dr_again = input('Would you like to roll again?: ')
                    if dr_again == 'Yes':
                        dr_play_again = 0
                    elif dr_again == 'No':
                        dr_play_again = 1
                    else:
                        print('Invalid input.')
            elif application == 'Currency Converter':
                #Currency converter
                class Currency:
                    def __init__(self, url):
                        #Gets data from request module
                        cc_data = requests.get(url).json()
                        self.rates = cc_data['rates']
                    def convert(self, cc_curr1, cc_curr2, cc_amount):
                        #Converts and returns the currency
                        cc_init_amount = cc_amount
                        if cc_cur1 != 'EUR':
                            cc_amount = cc_amount / self.rates[cc_curr1]
                        cc_amount = round(cc_amount * self.rates[cc_curr2], 2)
                        print('{} {} = {} {}'.format(cc_init_amount, cc_curr1, cc_amount, cc_curr2))
                    if __name__ == '__main__':
                        url = str.__add__('http://data.fixer.io/api/latest?access key=', YOUR_ACCESS_KEY)
                        cc_var = Currency(url)
                        cc_currency1 = input('Enter the currency you want to convert from: ')
                        cc_currency2 = input('Enter the currency you want to convert to: ')
                        cc_amount = float(input('How much currency?: '))
                        cc_var.convert(cc_currency1, cc_currency2, cc_amount)
            elif application == 'Settings':
                #Settings
                s = input()
            elif application == 'Graphing Tool':
                #Graphing tool
                #Works only with data science (matplotlib)
                try:
                    mpl_data_x = input('Data values for X axis (add spaces to separate): ')
                    mpl_data_y = input('Data values for Y axis (add spaces to separate): ')
                    mpl_data_x = mpl_data_x.split()
                    mpl_data_y = mpl_data_y.split()
                    plt.plot(mpl_data_x, mpl_data_y)
                    plt.ylabel('Y-axis')
                    plt.xlabel('X-axis')
                    plt.show()
                except:
                    print('An error has occurred. Make sure you entered valid values, values in ascending order, and values on the same line.')
            else:
                #Invalid application
                print('Application not found.')
    elif password_input != password:
        #Incorrect password, +1 attempt
        password_attempts += 1
print('Too many incorrect attempts. You have been locked out of the system.')
