from mahdix import *
import requests,re,time
from bs4 import BeautifulSoup as bs
done=[]
import json,urllib.request
sec=requests.Session()
from concurrent.futures import ThreadPoolExecutor


clear()
logo=("""\033[1;33m  
╔═════════════════════════════════════════════════╗\033[1;32m
║             WELCOME TO FB-SMM PANEL             ║\033[1;33m
║═════════════════════════════════════════════════║\033[1;33m                     
║\033[1;37m##     ##    ###    ##     ## ########  ####     ║
║\033[1;92m###   ###   ## ##   ##     ## ##     ##  ##      ║
║\033[1;93m#### ####  ##   ##  ##     ## ##     ##  ##      ║
║\033[1;91m## ### ## ##     ## ######### ##     ##  ##      ║
║\033[1;92m##     ## ######### ##     ## ##     ##  ##      ║
║\033[1;93m##     ## ##     ## ##     ## ##     ##  ##      ║
║\033[1;33m##     ## ##     ## ##     ## ########  ####     ║ 
║                                    \033[1;37mVERSION : 3  ║
║╭───────────\033[1;91m[POWERED BY MAHDI HASAN ]\033[1;33m────────────║
│ ╭──────────────────────────────────────────────╮│
│ │ [A] AUTHOR   :\033[0;37mMAHDI HASAN SHUVO              ││
│ │ \033[1;32m[F] FACEBOOK : m.me/bk4human                 ││
│ │ \033[1;32m[G]GITHUB    : SHUVO-BBHH                    ││ 
│ │ \033[1;37m[W] WHATSAPP : +8801616406924                ││
│ ╰─\033[1;33m─────────────────────────────────────────────╯│
╰\033[1;33m─────────────────────────────────────────────────╯\033[1;32m""")



#----------------------[My tools securaty]------------------------------------------------------------

clear()
print(logo)
inp_coki=input(f'{LI_YELLOW}Cookei : {LI_WHITE}')
clear()
print(logo)
print(mahdilinx())
print(f'{LI_CYAN}Use Multiple page id use /')
inpageeid=input(f'{LI_WHITE}PAGE ID : {LI_GREEN}').split('/')
print(mahdilinx())
pp_cng=[]
# cnnx=input(f'{LI_WHITE}DO you want to Change Profile & cover Photos :[y/n] {LI_GREEN}').lower()
# if cnnx in ['y']:
#     pp_cng.append('y')
# print(mahdilinx())
# unber=input(f'{LI_WHITE}Input Ids Email : {LI_GREEN}')#'100001244871589'
# print(mahdilinx())
# passx=input(f'{LI_MAGENTA}Input Ids Pssword : {LI_CYAN}')#'bk4human#37384@.com'
open('coki.txt','w',encoding='utf8').write(str(inp_coki))

locationx=[]
print(mahdilinx())
print(f'[1]{LI_CYAN} Bangladesh  {LI_WHITE}[2] {LI_YELLOW}Indial {LI_WHITE}[3]  {LI_CYAN}pakistan' )
inxc=input('===>> ')
if '1' in inxc:locationx.append('1')
if '2' in inxc:locationx.append('2')
if '3' in inxc:locationx.append('3')
else:locationx.append('1')
total_p=[]


names_fast = [
    "Aarav", "Abir", "Adnan", "Afnan", "Ahan", "Ahmed", "Aiden", "Akash", "Alam", "Ali",
    "Aman", "Amin", "Anik", "Anis", "Arif", "Arman", "Asher", "Ashik", "Asif", "Ayman",
    "Aziz", "Bashar", "Bilal", "Bodhi", "Daud", "Ehsan", "Emran", "Fahim", "Farhan", "Firoz",
    "Faisal", "Fazal", "Hadi", "Hamza", "Hasan", "Imran", "Irfan", "Ismail", "Jamal", "Jihan",
    "Kazi", "Khalid", "Kamran", "Karim", "Kashif", "Mahir", "Mahmud", "Mamun", "Mansur",
    "Mashrur", "Mehedi", "Minhaj", "Miraz", "Mizan", "Mobarak", "Moin", "Monir", "Morshed", "Mot"
 "Aarav", "Abir", "Adnan", "Afnan", "Ahan", "Ahmed", "Aiden", "Akash", "Alam", "Ali",
    "Aman", "Amin", "Anik", "Anis", "Arif", "Arman", "Asher", "Ashik", "Asif", "Ayman",
    "Aziz", "Bashar", "Bilal", "Bodhi", "Daud", "Ehsan", "Emran", "Fahim", "Farhan", "Firoz",
    "Faisal", "Fazal", "Hadi", "Hamza", "Hasan", "Imran", "Irfan", "Ismail", "Jamal", "Jihan",
    "Kazi", "Khalid", "Kamran", "Karim", "Kashif", "Mahir", "Mahmud", "Mamun", "Mansur",
    "Mashrur", "Mehedi", "Minhaj", "Miraz", "Mizan", "Mobarak", "Moin", "Monir", "Morshed", "Mot",
    "Nabil", "Nafis", "Nashit", "Nashr", "Nawaf", "Nawaz", "Nazim", "Niaz", "Nihad", "Nihit",
    "Nirav", "Nirban", "Nirjon", "Nirupam", "Nishan", "Nisit", "Nivaan", "Nizam", "Noman", "Noor",
    "Nuha", "Omar", "Omer", "Oni", "Opurbo", "Ornob", "Ovin", "Ovy", "Owais", "Owji",
    "Pankaj", "Parag", "Paras", "Paritosh", "Parth", "Pranav", "Prasad", "Prashant", "Pritam", "Progya",
    "Qamar", "Qasim", "Qazi", "Quamrul", "Rabbi", "Rabiul", "Rafat", "Rafi", "Rafiq", "Rahat",
    "Rahul", "Raihan", "Raisul", "Rakib", "Rakshak", "Rakin", "Rakshit", "Rana", "Ranjan", "Rashad",
    "Rashid", "Ravish", "Rehan", "Reza", "Rezwan", "Riad", "Riaz", "Rifat", "Rifqi", "Rimon",
    "Ripon", "Rishan", "Rishav", "Rishi", "Riyad", "Rizwan", "Rohan", "Rokib", "Roky", "Romel",
    "Rony", "Ruhan", "Ruhul", "Ruksar", "Sabbir", "Sabeer", "Sabir", "Sabit", "Sabuj", "Sachin",
    "Sadiq", "Sadman", "Safal", "Safiq", "Sagar", "Sagor", "Sahil", "Sajal", "Sajid", "Sakib",
    "Sakil", "Sakir", "Salim", "Salman", "Sami", "Samir", "Samit", "Samrat", "Samuel", "Sanaul",
    "Sanjay", "Santo", "Sarfaraz", "Sarim", "Sarwar", "Saswata", "Sayed", "Shabbir", "Shafi", "Shah",
    "Shahid", "Shahin", "Shahriar", "Shahrukh", "Shahzad", "Shakil", "Shamim", "Shams", "Shamsul",
    "Shan", "Shantanu", "Sharif", "Shariq", "Shariyar", "Shashi", "Shawkat", "Shayon", "Shazid",
    "Shihab", "Shohel", "Shohid", "Shuvo", "Siam", "Siddiq", "Sifat", "Sijan", "Sikandar", "Simanto",
    "Sinan", "Siraj", "Siraz", "Siyam", "Sk", "Sohail", "Soham", "Sohan", "Sohel", "Solaiman",
    "Sourav", "Subhan", "Sudip", "Sufian", "Sujan", "Suman", "Sumit", "Sunil", "Sunny", "Supriyo",
    "Suraj", "Surya", "Suvro", "Swadhin", "Swapan", "Swarnadeep", "Syed", "Tajwar", "Talha", "Tanay",
    "Tanbir", "Tanim", "Tanish", "Tanishq", "Tanmay", "Tanvir", "Tariq", "Tasnim", "Tawhid", "Tayyab",
    "Tuhin", "Tuhin", "Tushar", "Udbhav", "Uddalok", "Uddin", "Uddipan", "Uddipta", "Uday", "Udbhav",
    "Udeep", "Udit", "Ujjal", "Ujwal", "Umar", "Upamanyu", "Upendra", "Upoma", "Urbashi", "Urmi",
    "Urmila", "Urooj", "Urvi", "Usama", "Usha", "Ushashi", "Ushasi", "Uzma", "Uzra", "Vaibhav",
    "Vandana", "Vanita", "Varun", "Vasudev", "Vasundhara", "Ved", "Vedant", "Veer", "Vibha", "Vibhuti",
    "Vidhi", "Vidur", "Vidyut", "Vidya", "Vijay", "Vijaya", "Vikas", "Vikram", "Vikrant", "Vimal",
    "Vinay", "Vinaya", "Vineet", "Vinod", "Vinayak", "Vinita", "Vipin", "Vipul", "Viral", "Virat",
    "Vishal", "Vishnu", "Vishwa", "Vivek", "Vrinda", "Vrindavan", "Vritti", "Vyas", "Vyom", "Wahid",
    "Waqar", "Wasim", "Wasiq", "Yadunandan", "Yaduvir", "Yash", "Yashas", "Yashasvi", "Yasin", "Yashraj",
    "Yusuf", "Zaheer", "Zaib", "Zaid", "Zain", "Zakir", "Zaki", "Zakir", "Zaman", "Zarif",
    "Zeeshan", "Zenith", "Zeeshan", "Zeeshan", "Zia", "Zishan", "Zohaib", "Zubair", "Zunaid", "Zyad"

]
last_names = [
    "Rahman", "Ali", "Khan", "Ahmed", "Hasan", "Hossain", "Islam", "Chowdhury", "Haque", 
    "Ahmed", "Hussain", "Akhtar", "Khanam", "Begum", "Choudhury", "Akhter", "Uddin", "Chowdhury", 
    "Miah", "Sarker", "Mia", "Ahmed", "Siddique", "Hossain", "Parvin", "Akter", "Khan", 
    "Amin", "Alam", "Das", "Sultana", "Kabir", "Chowdhury", "Hoque", "Bashar", "Paul", 
    "Roy", "Dewan", "Shikder", "Saha", "Khatun", "Ahmed", "Dewan", "Sardar", "Biswas", 
    "Rahman", "Bepary", "Shil", "Laskar", "Akanda", "Sana", "Shaikh", "Sarder", "Sarkar", 
    "Sarker", "Rana", "Barman", "Baidya", "Saha", "Dey", "Nath", "Rani", "Gazi", 
    "Sha", "Dhar", "Nag", "Dutta", "Ray", "Mandal", "Goswami", "Banik", "Das", 
    "Karmakar", "Nath", "Gupta", "Bhuiyan", "Dasgupta", "Talukder", "Karim", "Dewan", "Mondal", 
    "Saha", "Sarker", "Sheikh", "Chakraborty", "Mandal", "Paul", "Biswas", "Barman", "Baidya", 
    "Roy", "Akanda", "Bepary", "Rani", "Sha", "Ray", "Nag", "Dey", "Sana", "Gazi"
]


def main():
    profile_id=random.choice(inpageeid)
    coki=open('coki.txt','r',encoding='utf8').read()
    token_app=[]
    headers_busness = {
    'authority': 'business.facebook.com',
    'accept': '*/*','accept-language': 'en-US,en;q=0.9,id;q=0.8,bn;q=0.7','content-type': 'application/x-www-form-urlencoded','dpr': '1',
    'origin': 'https://business.facebook.com','referer': 'https://business.facebook.com/business_locations/?page_id=110217271858863','sec-ch-prefers-color-scheme': 'light',
    'sec-ch-ua': '"Chromium";v="118", "Google Chrome";v="118", "Not=A?Brand";v="99"','sec-ch-ua-full-version-list': '"Chromium";v="118.0.5993.118", "Google Chrome";v="118.0.5993.118", "Not=A?Brand";v="99.0.0.0"',
    'sec-ch-ua-mobile': '?0','sec-ch-ua-model': '""',
    'sec-ch-ua-platform': '"Windows"','sec-ch-ua-platform-version': '"15.0.0"','sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin',
    'user-agent': W_ueragnt(),
    'viewport-width': '606','x-asbd-id': '129477','x-fb-lsd': '7UgDq2p0CMi17X6UzLGrI4',
    }

    headers_global = {
        'authority': 'www.facebook.com',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'accept-language': 'en-US,en;q=0.9,id;q=0.8,bn;q=0.7',
        'cache-control': 'max-age=0',
        'dpr': '1',
        'sec-ch-prefers-color-scheme': 'light',
        'sec-ch-ua': '"Chromium";v="118", "Google Chrome";v="118", "Not=A?Brand";v="99"',
        'sec-ch-ua-full-version-list': '"Chromium";v="118.0.5993.118", "Google Chrome";v="118.0.5993.118", "Not=A?Brand";v="99.0.0.0"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-model': '""',
        'sec-ch-ua-platform': '"Windows"',
        'sec-ch-ua-platform-version': '"15.0.0"',
        'sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate',
        'sec-fetch-site': 'same-origin',
        'sec-fetch-user': '?1',
        'upgrade-insecure-requests': '1',
        'user-agent':W_ueragnt(),
        'viewport-width': '576',
    }
    headers_grapql = {
        'authority': 'www.facebook.com','accept': '*/*','accept-language': 'en-US,en;q=0.9,id;q=0.8,nl;q=0.7','content-type': 'application/x-www-form-urlencoded','dpr': '1','origin': 'https://www.facebook.com','referer': 'https://www.facebook.com/groups/610487559129086/',
        'sec-ch-prefers-color-scheme': 'light', 'sec-ch-ua': '"Not_A Brand";v="8", "Chromium";v="120", "Google Chrome";v="120"','sec-ch-ua-full-version-list': '"Not_A Brand";v="8.0.0.0", "Chromium";v="120.0.6051.2", "Google Chrome";v="120.0.6051.2"',
        'sec-ch-ua-mobile': '?0','sec-ch-ua-model': '""',
        'sec-ch-ua-platform': '"Windows"','sec-ch-ua-platform-version': '"15.0.0"','sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors','sec-fetch-site': 'same-origin','viewport-width': '847','x-asbd-id': '129477', 'x-fb-friendly-name': 'GroupCometJoinForumMutation','x-fb-lsd': 'wGh6ACr3OJ2v2rPBdXy-1o',
    }
    headers_mbasic = {'authority': 'mbasic.facebook.com',
        'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7','accept-language': 'en-US,en;q=0.9,id;q=0.8,bn;q=0.7',
        'cache-control': 'max-age=0','dpr': '1','sec-ch-prefers-color-scheme': 'light','sec-ch-ua': '"Chromium";v="118", "Google Chrome";v="118", "Not=A?Brand";v="99"',
        'sec-ch-ua-full-version-list': '"Chromium";v="118.0.5993.117", "Google Chrome";v="118.0.5993.117", "Not=A?Brand";v="99.0.0.0"','sec-ch-ua-mobile': '?0','sec-ch-ua-model': '""','sec-ch-ua-platform': '"Windows"','sec-ch-ua-platform-version': '"15.0.0"','sec-fetch-dest': 'document',
        'sec-fetch-mode': 'navigate','sec-fetch-site': 'none','sec-fetch-user': '?1','upgrade-insecure-requests': '1','user-agent': W_ueragnt(),'viewport-width': '708',}
    headers_graph = {
                'authority': 'graph.facebook.com',
                'accept': '*/*',
                'accept-language': 'en-US,en;q=0.9,id;q=0.8,bn;q=0.7',
                'content-type': 'application/x-www-form-urlencoded',
                'origin': 'https://business.facebook.com',
                'referer': 'https://business.facebook.com/',
                'sec-ch-ua': '"Chromium";v="118", "Google Chrome";v="118", "Not=A?Brand";v="99"',
                'sec-ch-ua-mobile': '?0',
                'sec-ch-ua-platform': '"Windows"',
                'sec-fetch-dest': 'empty',
                'sec-fetch-mode': 'cors',
                'sec-fetch-site': 'same-site',
                'user-agent': W_ueragnt(),
            }
    headers_bsne_global = {
            'authority': 'business.facebook.com','accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7','accept-language': 'en-US,en;q=0.9,id;q=0.8,bn;q=0.7','cache-control': 'max-age=0',
            'cookie':coki ,'dpr': '1',
            'sec-ch-prefers-color-scheme': 'light','sec-ch-ua': '"Chromium";v="118", "Google Chrome";v="118", "Not=A?Brand";v="99"',
            'sec-ch-ua-full-version-list': '"Chromium";v="118.0.5993.118", "Google Chrome";v="118.0.5993.118", "Not=A?Brand";v="99.0.0.0"','sec-ch-ua-mobile': '?0','sec-ch-ua-model': '""',
            'sec-ch-ua-platform': '"Windows"','sec-ch-ua-platform-version': '"15.0.0"','sec-fetch-dest': 'document','sec-fetch-mode': 'navigate','sec-fetch-site': 'same-origin','sec-fetch-user': '?1','upgrade-insecure-requests': '1','user-agent': W_ueragnt(),'viewport-width': '433',    }
    
    page_s=requests.get(f'https://www.facebook.com/profile.php?id={profile_id}',headers=headers_global,cookies={'cookie':coki}).text
    page_id=re.search('"associated_page_id":"(.*?)"',str(page_s)).group(1)
    def set_avail():
        try:
            datax2 = {
            'dpr':re.search('"pr":(.*?),',str(page_s)).group(1),
            'fb_dtsg':re.search('"DTSGInitialData",\[\],{"token":"(.*?)"}',str(page_s)).group(1),
            'jazoest':re.search('&jazoest=(.*?)"',str(page_s)).group(1),
            'lsd':re.search('"LSD",\[\],{"token":"(.*?)"}',str(page_s)).group(1),
            'page_id': page_id,
            'remove_address_only': 'false',
            '__user': re.search('__user=(.*?)&',str(page_s)).group(1),
            '__a': '1',
            '__req': 'j',
            '__hs': '19660.BP:DEFAULT.2.0..0.0',
            }
            response = requests.post('https://business.facebook.com/pages/locations/whitelist/', cookies={'cookie':coki}, headers=headers_busness, data=datax2)
        except:pass
    set_avail()
    def chake_cooke():
        def login_fb():
                free_fb = session.get('https://mbasic.facebook.com/login/?next=https%3A%2F%2Fdevelopers.facebook.com%2Ftools%2Fdebug%2F&refsrc=deprecated&_rdr').text
                log_data = {
                    "lsd":re.search('name="lsd" value="(.*?)"', str(free_fb)).group(1),
                    "jazoest":re.search('name="jazoest" value="(.*?)"', str(free_fb)).group(1),
                    "m_ts":re.search('name="m_ts" value="(.*?)"', str(free_fb)).group(1),
                    "li":re.search('name="li" value="(.*?)"', str(free_fb)).group(1),
                    "try_number":"0",
                    "unrecognized_tries":"0",
                    # "email":unber,
                    # "pass":passx,
                    "login":"Log In"}
                lo = session.post('https://x.facebook.com/login/device-based/regular/login/?next=https%3A%2F%2Fdevelopers.facebook.com%2Ftools%2Fdebug%2F&amp;refsrc=deprecated&amp;lwv=100',data=log_data,headers=headers_mbasic).text
                log_cookies=session.cookies.get_dict().keys()
                if 'c_user' in log_cookies:
                    cokix=";".join([key+"="+value for key,value in session.cookies.get_dict().items()])
                    open('coki.txt','w',encoding='utf8').write(str(cokix))
                    print('loging done')
                    main()
                else:exit()
        try:
            req1=requests.get('https://www.facebook.com/profile.php',headers=headers_global,cookies={'cookie':coki})
            rett=requests.get(f'https://www.facebook.com/profile.php?id={profile_id}',headers=headers_global,cookies={'cookie':coki})
            global jazoest
            jazoest=re.search('&jazoest=(.*?)"',str(rett.text)).group(1)
            sop=html(req1.text, 'html.parser')
            if any(phrase in sop for phrase in ['You must log in to continue.', 'Log in', 'Forgotten', 'Password','Log in to Facebook']):
                login_fb()
            else:
                global name_id,name_page
                name_id=str(re.search('"User","name":"(.*?)"',str(req1.text)).group(1))
                name_page=str(re.search('"User","name":"(.*?)"',str(page_s)).group(1))
                return rett.text
        except:
            login_fb()
    def get_token():
        try:
            paramsx = {
                'page_id': page_id,}
            response_bsness = requests.get('https://business.facebook.com/business_locations/', params=paramsx, headers=headers_bsne_global,cookies={'cookie':coki})
            token_my=re.search('"(EAAGN.*?)"', str(response_bsness.text)).group(1)
            ACCOUNT_ID=re.search('"ACCOUNT_ID":"(.*?)"', str(response_bsness.text)).group(1)
            json_data = requests.get(
            f'https://graph.facebook.com/v16.0/{ACCOUNT_ID}/facebook_pages?access_token={token_my}&_reqName=object%3Auser%2Ffacebook_pages&_reqSrc=LMOwnedPageListDataManager&fields=access_token%2Cbusiness%2Cdescription%2Cglobal_brand_root_id%2Chas_transitioned_to_new_page_experience%2Cid%2Cname%2Csingle_line_address%2Cpicture.type(small)%2Clocation%7Bcity%2Ccity_id%2Ccountry%2Ccountry_code%2Clatitude%2Clongitude%2Cstreet%2Czip%7D%2Cuserpermissions.limit(1000)%7Bbusiness%2Crole%2Cuser%7D%2Croles.limit(1000)%2Clocations.limit(0).summary(total_count)%2Cparent_page&is_promotable=true&limit=300&locale=en_US&method=get&pretty=0&suppress_http_code=1&xref=f32f0ae32166964',
                cookies={'cookie':coki},headers=headers_graph,).text
            data = json.loads(json_data)
            for entry in data['data']:
                access_token = entry['access_token']
                user_id = entry['id']
                name = entry['name']
                if page_id in user_id:
                    # print(f'Access Token: {access_token}')
                    # print(f'User ID: {user_id}')
                    access_tokenx=access_token
                    # print(f'Name: {name}')
                    token_app.append(access_token)
                    return (response_bsness.text,access_tokenx)
        except:
            chake_cooke()
            #print('Change Cookes')
            #exit()
 #---------------------------delete all page----------------------


#---------------------------------------------------------------------
    chake_cooke()
    req=get_token()[0]
    token=get_token()[1]
    #=========[Page UID]============
    def uidxx(pagiii):
        headers_global['user-agent'] = W_ueragnt()
        reqx=requests.get(f'https://www.facebook.com/{pagiii}',headers=headers_global).text
        uid=re.search('"userID":"(.*?)"',str(reqx)).group(1)
        return uid
    def create_page():
        try:
            headers_busness = {
                'authority': 'graph.facebook.com','accept': '*/*','accept-language': 'en-US,en;q=0.9,id;q=0.8,bn;q=0.7',
                'content-type': 'application/x-www-form-urlencoded',
                'origin': 'https://business.facebook.com','referer': 'https://business.facebook.com/','sec-ch-ua': '"Chromium";v="118", "Google Chrome";v="118", "Not=A?Brand";v="99"','sec-ch-ua-mobile': '?0','sec-ch-ua-platform': '"Windows"','sec-fetch-dest': 'empty',
                'sec-fetch-mode': 'cors','sec-fetch-site': 'same-site',
                'user-agent': W_ueragnt(),}          
            if '1' in locationx:
                data=['153294|24.6774082|89.951882|Dhanbari', '163942|22.2540799|91.17143993859978|Noakhali', '167204|25.8038041|88.9002878674934|Saidpur', '166198|24.4936037|89.51715561156959|Raiganj', '168536|24.5046953|89.1452444|Singra', '161252|24.7840607|89.2538108|Magura', '147553|22.4934035|90.3548015|Barishal', '148314|22.8857167|89.52143814127754|Bhairab', '152090|23.4610615|91.1808748|Comilla', '165924|23.2362647|91.1198271|Laksam', '149469|23.96059985|91.11908934668182|Brahmanbaria', '164582|21.2835149|92.1005505|Palang', '168218|25.0228367|90.0149736|Sherpur', '159886|22.9372087|89.2852741|Khulna', '163360|24.8073229|88.9445447|Naogaon', '163068|25.9714891|89.6882886|Nageswari', '162516|22.658875899999998|89.79203014514101|Mithapukur', '168495|23.8152051|90.1384254|Singair', '157303|23.1665256|89.2094419|Jessore', '170367|25.6558768|89.6191027|Ulipur', '159300|23.21477295|91.95910219841397|Khagrachari', '161079|23.1675177|90.2047265|Madaripur', '148757|22.1435694|90.79040887147522|Bhola', '147518|24.8916724|90.8908672|Barhatta', '155758|24.3746027|91.41402723390942|Habiganj', '164660|26.32215705|88.5477309406956|Panchagarh', '155618|24.7358854|91.6852476|Sylhet', '163446|23.6236732|90.4988075|Narayanganj', '170369|24.3133121|89.5696836|Ullapara', '163310|23.1695939|91.1981807|Nangalkot', '168135|24.1837384|89.594514|Shahzadpur', '166427|23.102675|90.8588216|Ramganj', '151453|25.033745|91.6618288|Chhatak', '154969|23.7644025|90.389015|Dhaka', "152092|21.176647099999997|92.00350503412564|Cox's", '155609|24.7600679|90.5703878|Gouripur', '160263|21.8220607|90.1202517|Kuakata', '169312|25.0671031|91.3985824|Sunamganj', '165334|22.0084243|90.38268272700293|Patuakhali', '151899|25.5850605|89.6622435|Chilmari', '166140|24.0068082|89.2448341|Pabna', '149258|25.8623371|88.6532342|Birganj', '165568|22.50956015|90.00725950308801|Pirojpur', '155132|25.2660298|89.2599561|Ghoraghat', '157759|23.1504621|89.2700099|Kachua', '150266|22.6800466|91.8839938|Chittagong', '163411|25.0748842|90.391651|Narail', '162931|24.8889305|90.3845187|Mymensingh', '160557|23.8987955|89.1295536|Kushtia', '153824|23.6174015|90.1208791|Dohar', '158121|21.9860055|90.2232185|Kalapara', '161350|23.3564755|88.9180011|Maheshpur', '162669|22.480034|89.80357064574076|Morrelganj', '157303|22.9372087|89.2852741|Khulna', '160403|22.4934035|90.3548015|Barisal', '152902|23.5373475|90.7152458|Daudkandi', '152060|24.1973193|91.5202411|Chunarughat', '153157|25.1648405|89.7627865|Dewanganj', '151411|23.046112049999998|91.48502399505728|Chhagalnaiya', '160777|22.3410585|90.7334333|Lalmohan', '169547|24.7107335|91.755361|Tajpur', '167886|22.7166509|89.0749857|Satkhira', '163038|24.0532552|89.8739848|Nagarpur', '154391|24.1606327|89.4427491|Faridpur', '154969|23.9456166|90.2526382|Dhaka', '157022|24.9255866|89.9436684|Jamalpur', '149238|25.3905537|88.991278|Birampur', '155320|25.1339117|89.3857832|Gobindaganj', '170235|22.9053736|89.8990776|Tungipara', '163742|24.89156685|90.71253264209183|Netrokona', '146674|21.787476|92.41247516698711|Bandarban', '146229|24.2146664|90.9523478|Bajitpur', '149416|24.8500662|89.3728431|Bogura', '168703|22.8321363|91.2791324|Sonagazi', '160737|22.9445365|90.8276345|Lakshmipur', '162491|24.1042894|90.097894|Mirzapur', '166620|23.9045257|89.5685712|Raninagar', '156212|22.5051095|91.8088601|Hathazari', '148757|22.4934035|90.3548015|Barisal', '168224|24.6813931|88.1582985|Shibganj', '155807|23.2512936|90.8526116|Hajiganj', '168536|24.4131849|88.9866684|Natore', '159958|25.899303|89.0169223|Kishoreganj', '161939|23.83298355|89.9666878246911|Manikganj', '153840|26.1054216|88.8191332|Domar', '162953|23.8846959|90.9699944|Nabinagar', '154036|25.1238305|90.6781412|Durgapur', '166582|22.6509208|92.1814332|Rangamati', '170005|23.773143|90.3591626|Thakurgaon', '151899|25.6376135|89.0826381|Rangpur', '158196|25.9678732|89.2082255|Kaliganj', '155493|23.0049937|89.8303176|Gopalganj', '148096|24.0779947|89.6103537|Bera', '154483|23.1554703|91.4326469|Fulgazi', '160966|22.0442598|92.1079198|Lohagara', '165882|24.9399329|90.602308|Purbadhala', '158755|24.4651227|90.8690233|Karimganj', '168868|23.1393587|90.4404373|Damudya', '168218|24.8889305|90.3845187|Mymensingh', '163623|24.5954428|88.2707613|Nawabganj', '165800|24.3715513|88.5921038|Rajshahi', '168759|23.7536859|90.3765857|Sonargaon', '160310|24.5226336|92.0340732|Kulaura', '160778|24.6285432|89.0376862|Rajshahi', '162649|22.4679228|89.6040074|Mongla', '148676|24.0202276|88.9971604|Bheramara', '154761|23.8178712|88.7497084|Gangni', '161093|23.8517093|90.673661|Madhabdi', '156692|24.177392400000002|88.96198186126239|Ishurdi', '153756|25.6260712|88.6346228|Dinajpur', '169643|24.2738464|89.9377198|Tangail', '148947|23.7333337|90.4121528|Bijoynagar', '146631|22.7834892|90.159408|Banaripara', '169322|25.5669663|89.5227662|Sundarganj', '160778|25.9163848|89.4461215|Lalmonirhat', '158166|24.3786759|90.2003249|Kalia', '162169|22.2875917|89.9592718|Mathbaria', '149399|22.3717421|91.9095044|Boalkhali', '164926|25.6575053|88.9163662|Parbatipur', '168570|24.4566253|89.7081281|Sirajganj', '163516|23.9197152|90.7152981|Narsingdi', '168277|21.90968275|89.19662771922239|Shyamnagar', '154459|23.01276015|91.40492316624264|Feni', '165334|22.0084243|90.38268272700293|Patuakhali', '168224|24.6813931|88.1582985|Shibganj', '167671|21.902126250000002|89.83428443092562|Sarankhola', '160778|24.3715513|88.5921038|Rajshahi', '169505|24.89922|91.8685271|Sylhet', '155807|23.2512936|90.8526116|Hajiganj', '153756|25.6260712|88.6346228|Dinajpur', '163068|25.7569808|89.241459|Rangpur', '159886|22.8171664|89.563759|Khulna', '170005|26.0199568|88.4688764|Thakurgaon', '160403|22.7047521|90.370729|Barisal', '159958|24.4339822|90.7857232|Kishoreganj', '154433|22.7061834|91.7222974|Fatikchari', '146229|24.2146664|90.9523478|Bajitpur', '150266|22.333778|91.8344348|Chittagong', '162931|24.7482129|90.4099158|Mymensingh', '165800|24.8500662|89.3728431|Bogra', '153824|23.6174015|90.1208791|Dohar', '160558|23.8987955|89.1295536|Kushtia', '160778|25.9163848|89.4461215|Lalmonirhat', '161079|23.1675177|90.2047265|Madaripur', '169856|20.8684566|92.298748|Teknaf', '148676|24.0202276|88.9971604|Bheramara', '148757|22.1435694|90.79040887147522|Bhola', '167886|22.7166509|89.0749857|Satkhira', '148006|24.1048461|90.8520464|Belabo', '161254|22.50956015|90.00725950308801|Pirojpur', '149468|23.96059985|91.11908934668182|Brahmanbaria', '154969|23.9997558|90.4173629|Gazipur', '160740|22.9445365|90.8276345|Lakshmipur', '148314|24.056768|90.9800203|Bhairab', "152092|21.176647099999997|92.00350503412564|Cox's", '148381|22.487683|90.0643776|Bhandaria', '151899|25.5850605|89.6622435|Chilmari', '154459|23.01276015|91.40492316624264|Feni', '152090|23.4610615|91.1808748|Comilla', '166427|23.102675|90.8588216|Ramganj', '168218|25.0228367|90.0149736|Sherpur', '157303|23.1665256|89.2094419|Jessore', '169643|24.2507461|89.9151479|Tangail', '145864|22.6554781|89.7941813|Bagerhat', '155759|24.3875279|91.412045|Habiganj', '163516|23.9197152|90.7152981|Narsingdi', '164926|25.6575053|88.9163662|Parbatipur', '154969|23.7644025|90.389015|Dhaka', '150266|23.2252149|90.7111818|Chandpur', '169312|25.0671031|91.3985824|Sunamganj', '163411|23.175|89.505|Narail', '146674|21.787476|92.41247516698711|Bandarban', '148314|24.0511302|90.8700871|Bhairab', '166219|22.97033595|90.6998691343447|Raipur', '151411|23.046112049999998|91.48502399505728|Chhagalnaiya', '166140|24.0068082|89.2448341|Pabna', '161252|23.4880772|89.4201824|Magura', '154391|23.6040182|89.8415542|Faridpur', '161939|23.83298355|89.9666878246911|Manikganj', '163446|23.6236732|90.4988075|Narayanganj']
                number=f'+8801{random.randint(5,9)}{random8()}'
            if '2' in locationx:
                data=['1036641|31.3837484|76.3754353|nangal', '1021193|20.0967555|79.50454752230621|chandrapur', '1043878|28.4646148|77.0299194|gurgaon', '1032384|10.5270099|76.214621|thrissur', '1029226|21.1498134|79.0820556|nagpur', '1028521|21.5174104|70.4642754|junagadh', '1031520|16.7028412|74.2405329|kolhapur', '1016294|31.6343083|74.8736788|amritsar', '1042485|17.63612885|74.29827807601782|satara', '2678038|11.71597955|79.52096942061098|panruti', '1021944|22.8992251|88.3921337|chinsurah', '2677331|19.0308262|73.0198537|navi', '1046559|22.2973142|73.1942567|vadodara', '1022278|11.0018115|76.9628425|coimbatore', '1018016|23.235601|87.0660229|bankura', '1019699|19.362530800000002|73.08048927121621|bhiwandi', '1033379|30.9090157|75.851601|ludhiana', '1019517|22.8571157|88.3971976|bhatpara', '2802982|17.9820644|79.5970954|warangal', '1047061|17.7231276|83.3012842|visakhapatnam', '1041373|28.9707183|79.3972845|rudrapur', '1041927|21.4706422|83.98368580351055|sambalpur', '1019841|20.9946183|75.83962967509835|bhusawal', '1033334|28.6711527|77.4120356|ghaziabad', '2677370|19.64197115|74.7007089796353|shrirampur', '1041825|11.6549142|78.1584923|salem', '1036334|21.1498134|79.0820556|nagpur', '1045720|12.22713775|79.07012882091152|tiruvannamalai', '1024671|27.1745638|81.10567144095782|fatehpur', '1045272|19.1943294|72.9701779|thane', '2676821|9.4980001|76.333482|alappuzha', '2803047|17.9820644|79.5970954|warangal', '1039737|18.521428|73.8544541|pune', '1027316|24.7991162|93.9364419|imphal', '1046195|23.1885131|75.7716562|ujjain', '1026115|17.166667|77.083333|gulbarga', '1027128|15.266493|76.3872297|hospet', '2807600|26.4609135|80.3217588|kanpur', '1038444|11.71597955|79.52096942061098|panruti', '1042077|17.1726928|74.58676543279755|sangli', '1043903|17.84990665|75.27632027348457|solapur', '1045407|10.5270099|76.214621|thrissur', '1027130|12.7328844|77.8309478|hosur', '1038461|18.96558885|73.10288130582491|panvel', '1015906|18.521428|73.8544541|pune', '1024587|26.8197814|79.06040300081438|etawah', '1029515|26.4609135|80.3217588|kanpur', '1033564|13.3400771|77.1006208|tumkur', '1038394|29.3912753|76.9771675|panipat', '1035873|30.4692|74.5182|muktsar', '1031366|9.9674277|76.2454436|kochi', '1036249|10.805627600000001|79.824659783024|nagapattinam', '1018803|26.0992137|74.3127044|beawar', '1025686|22.7785001|73.6245157|godhra', '1024413|21.1896499|81.2851077|durg', '2677465|20.4686|85.8792|cuttack', '1043119|27.0366038|78.6514361805649|shikohabad', '1015741|23.0216238|72.5797068|ahmedabad', '1028764|29.822820749999998|76.37830986647243|kaithal', '1029139|26.1805978|91.753943|guwahati', '1044549|16.8102437|81.526592|tadepalligudem', '1023753|22.4732415|70.0552102|jamnagar', '1019761|23.2584857|77.401989|bhopal', '1026505|12.3051828|76.6553609|mysore', '1016457|21.6293206|72.9945103|ankleshwar', '1024640|28.4646148|77.0299194|gurgaon', '1040681|28.8014001|79.0284337|rampur', '1032218|23.7302149|86.8396711|kulti', '1026262|16.2915189|80.4541588|guntur', '1018077|23.550075|74.446294|banswara', '1046968|16.5087573|80.6185089|vijayawada', '1023824|27.4844597|94.9019447|dibrugarh', '1024409|23.5350475|87.3380425|durgapur', '1026892|23.9675151|85.43884568595615|hazaribagh', '1021093|22.8639237|88.3703496|chandannagar', '1041595|30.019648500000002|77.5929424528558|saharanpur', '1015958|27.833333|78.166667|aligarh', '1034549|30.7334421|76.7797143|chandigarh', '1016732|23.6871297|86.9746587|asansol', '1033334|28.7317295|77.2900919|loni', '1026260|15.11965065|77.45529027323644|guntakal', '1041929|32.7185614|74.8580917|jammu', '1019965|28.0159286|73.3171367|bikaner', '1040241|25.680653900000003|88.12464576019889|raiganj', '1020715|25.562071500000002|84.01567204651289|buxar', '1044914|11.0428925|76.0807838|malappuram', '1036286|27.2000843|73.7377453|nagaur', '1035018|25.234778849999998|81.33109081010687|mau', '1030687|22.34309|87.3012875|kharagpur', '1027247|16.6959348|74.4555755|ichalkaranji', '1039403|28.690806600000002|79.83107248812297|pilibhit', '1015568|27.1752554|78.0098161|agra', '1036478|17.0504406|79.2669235|nalgonda', '1035082|24.7991162|93.9364419|imphal', '1015924|9.4980001|76.333482|alappuzha', '1029300|12.9647163|79.9839686|kanchipuram', '1036637|15.475377349999999|78.47855756523148|nandyal', '1016321|17.7231276|83.3012842|visakhapatnam', '1042460|24.9001003|84.0182110684575|sasaram', '1041621|25.28086285|87.6211746273445|sahibganj', '1029634|10.91564885|79.80694879844232|puducherry', '1031712|22.3547468|82.7110855|korba', '1038796|28.4646148|77.0299194|gurgaon', '1027344|22.7203616|75.8681996|indore', '1046948|23.5208128|77.8063184|vidisha', '1028222|25.354864550000002|78.42564420838272|jhansi', '2677653|31.3837484|76.3754353|nangal', '1024944|23.0718743|70.131715|gandhidham', '1044111|34.0747444|74.8204443|srinagar', '1034961|27.633333|77.583333|mathura', '1027479|23.1608938|79.9497702|jabalpur', '1032254|10.9645549|79.37173036154906|kumbakonam', '1046861|12.7948109|79.0006410968549|vellore', '1026363|26.2037247|78.1573628|gwalior', '2677648|31.3837484|76.3754353|nangal', '2674292|30.206791|74.9463699|bathinda', '1029837|29.6803266|76.9896254|karnal']
                number=f'+9198{random8()}'
            if '3' in locationx:
                data=['1800796|24.8546842|67.0207055|Karachi', '1796084|33.6938118|73.0651511|Islamabad', '1822222|33.5914237|73.0535122|Rawalpindi', '1825957|31.4220558|73.0923253|Faisalabad', '1765919|30.197838|71.4719683|Multan', '1820949|30.1957677|67.0172447|Quetta', '1818989|34.0123846|71.5787458|Peshawar', '1816513|31.5656822|74.3141829|Lahore', '1792796|32.1525312|74.1933745|Gujranwala', '1827865|32.4935378|74.5411575|Sialkot', '1824942|32.08535155|72.67917434961666|Sargodha', '1768090|29.394644|71.6638747|Bahawalpur', '1821159|28.416667|70.5|Rahim', '1797932|33.6748125|72.6963493|Jhang', '1827094|31.7085285|73.9864014|Sheikhupura', '1811172|34.1937969|72.0451467|Mardan', '1812997|25.5262817|69.0110617|Mirpur', '1804508|33.5967144|71.4399944|Kohat', '1792799|32.5686782|74.071481|Gujrat', '1807952|27.5564798|68.2101509|Larkana', '1764266|34.1436136|73.2132747|Abbottabad', '1813010|27.6961883|68.8588754|Sukkur', '1817229|34.0155606|71.981283|Nowshera', '1812591|34.7725022|72.3606728|Mingora', '1779550|31.7223135|72.9802538|Chiniot', '1800247|32.4132826|74.1637877|Kamoke', '1796324|28.2813094|68.4364361|Jacobabad', '1815136|30.0778083|71.1888419|Muzaffargarh', '1814928|31.8010863|74.2540999|Muridke', '1798001|32.9247256|73.719388|Jhelum', '1827466|27.9577983|68.6465513|Shikarpur', '1793558|32.072546|73.6857558|Hafizabad', '1802534|30.3022528|71.9278916|Khanewal', '1804508|33.5967144|71.4399944|Kohat', '1781848|30.0321374|70.6401114|Dera', '1810519|32.5846351|73.4914169|Mandi', '1810521|30.1588005|72.6796973|Burewala', '1799122|31.1482371|72.6859082|Gojra', '1814958|33.9056829|73.392674|Murree', '1823104|28.3086664|70.1283004|Sadiqabad', '1768089|29.9935922|73.2527621|Bahawalnagar', '1832091|30.9777056|72.4860799|Toba', '1766956|33.7695323|72.3610911|Attock', '1802162|27.5268953|68.7593983|Khairpur', '1781381|32.3323692|74.352516|Daska', '1810519|32.425641850000005|73.47458142932908|Bahauddin', '1792756|33.2543205|73.3065712|Gujar', '1800059|30.7269883|72.6450218|Kamalia', '1833370|30.0|72.333333|Vehari', '1804753|30.4949072|70.971156|Kot', '1817229|34.0155606|71.981283|Nowshera', '1804028|27.8000135|66.6166537|Khuzdar', '1778082|32.932827|72.8629763|Chakwal', '1781869|31.827527|70.9090919|Dera', '1829523|34.2215152|72.1025761|Swabi', '1808326|29.5390395|71.6344196|Lodhran', '1812591|34.7725022|72.3606728|Mingora', '1817988|30.3422503|73.3891875|Pakpattan', '1812494|32.5705533|71.5239763|Mianwali', '1798001|32.9247256|73.719388|Jhelum', '1823104|28.3086664|70.1283004|Sadiqabad', '1797932|33.6748125|72.6963493|Jhang', '1809805|34.5730269|71.9318872|Malakand', '1766956|33.7695323|72.3610911|Attock', '1794792|33.9944889|72.9331737|Haripur', '1785766|33.5216412|73.9076096|Kotli', '1830112|25.7620954|68.6578079|Tando', '1772786|33.2853361|73.1698094|Bhakkar', '1779620|29.79365915|72.8572781745865|Chishtian', '1802162|27.5268953|68.7593983|Khairpur', '1794998|29.6889811|72.5525446|Hasilpur', '1766571|30.2944504|73.0589418|Arifwala', '1823104|28.3086664|70.1283004|Sadiqabad', '1810977|34.3286855|73.1993125|Mansehra', '1825925|27.8468014|67.908116|Shahdadkot', '1828430|28.5181349|68.5435959|Sohbatpur', '1795394|27.2099599|68.4154594|Hingorja', '1796990|32.3316194|74.6184078|Jampur', '1833211|28.1830764|68.0541183|Usta', '1825926|25.9217599|68.6223211|Shahdadpur', '1818369|27.8131008|69.167099|Pano', '1797552|29.5105224|70.8459377|Jatoi', '1830157|25.122798|68.5343177|Tando', '1794856|29.6104977|73.1388889|Harunabad', '1801372|28.4322915|69.5814755|Kashmor', '1765663|29.3818018|70.9097965|Alipur', '1787166|27.9939917|69.3134549|Ghotki', '1805714|32.5873613|74.4949718|Kotli', '1823386|31.0|72.0|Punjab', '1795700|25.4075358|68.36134563257718|Hyderabad', '1807952|27.5564798|68.2101509|Larkana', '1816811|33.1486351|73.7482102|Mirpur', '1802897|32.8100237|73.8663245|Kharian', '1816030|32.1009752|74.872238|Narowal', '1817565|30.8091281|73.4493301|Okara', '1817988|30.3422503|73.3891875|Pakpattan', '1827466|27.9577983|68.6465513|Shikarpur', '1773268|32.9740589|74.0738531|Bhimber', '1800424|28.2449018|69.1814167|Kandhkot', '1834267|32.433995249999995|74.13088162810784|Wazirabad', '1800247|32.4132826|74.1637877|Kamoke', '1823104|28.3086664|70.1283004|Sadiqabad', '1772843|32.2710743|72.896564|Bhalwal', '1830117|25.2934734|68.6095986|Tando', '1819843|30.7654576|72.4344064|Pir', '1827865|32.4935378|74.5411575|Sialkot', '1831415|24.7469|67.9240283|Thatta', '1823386|30.6715098|73.1110572|Sahiwal', '1817991|26.0470447|68.9492402|Sanghar', '1794886|33.8218473|72.6873895|Hasan', '1793425|25.1479816|62.3254553|Gwadar', '1815135|34.3767316|73.4767389|Muzaffarabad', '1769472|32.9857007|70.6036017|Bannu', '1807423|32.699529|73.9576582|Lala', '1821159|28.416667|70.5|Rahim', '1825652|34.2146534|71.5559253|Shabqadar', '1810977|34.3286855|73.1993125|Mansehra', '1773187|32.4820009|72.9110524|Bhera', '1817988|30.3422503|73.3891875|Pakpattan', '1778082|32.932827|72.8629763|Chakwal', '1803964|32.2903666|72.3515792|Khushab', '1767590|24.6551671|68.8401509|Badin', '1817988|30.3422503|73.3891875|Pakpattan', '1825926|25.9217599|68.6223211|Shahdadpur', '1811706|25.0441564|68.6589358|Matli', '1787166|27.9939917|69.3134549|Ghotki', '1828263|27.0400167|67.8466955|Sita', '1833211|28.1830764|68.0541183|Usta', '1817991|26.0470447|68.9492402|Sanghar', '1803381|27.9282686|68.340389|Khipro', '1785747|27.3523967|68.5240326|Gambat', '1821864|27.287029|68.50438|Ranipur', '1825925|27.8468014|67.908116|Shahdadkot', '1813804|26.6636199|68.0024421|Moro', '1786918|28.1395069|69.080266|Ghauspur', '1830267|28.2786048|68.9983907|Tangwani', '1805046|25.2861296|69.2461434|Kot', '1785278|29.1935179|72.8548724|Fort', '1799731|29.0333406|66.5843344|Kalat', '1804028|27.8000135|66.6166537|Khuzdar', '1833211|28.1830764|68.0541183|Usta', '1829359|28.4945421|66.264015|Surab', '1818672|25.264384|63.4723455|Pasni', '1802845|28.5807325|65.4207071|Kharan', '1811602|29.800043|66.8500394|Mastung', '1832642|26.0027894|63.0505609|Turbat', '1818308|26.9616074|64.1153339|Panjgur', '1793425|25.1479816|62.3254553|Gwadar', '1817604|25.2105634|64.6374914|Ormara', '1780577|28.8963483|64.4097124|Dalbandin', '1817475|29.550001|66.0166996|Nushki', '1794819|30.100492|67.9379629|Harnai', '1827895|29.5500097|67.8833398|Sibi', '1808815|29.863922799999997|67.32507712110223|Mach', '1835249|30.3810473|67.7262144|Ziarat', '1808485|30.366865|68.6000654|Loralai', '1769923|29.9003125|69.5230398|Barkhan', '1815007|31.086741|69.88726930212262|Musakhel', '1804028|27.8000135|66.6166537|Khuzdar', '1799731|29.0333406|66.5843344|Kalat', '1818308|26.9616074|64.1153339|Panjgur', '1802845|28.5807325|65.4207071|Kharan', '1832642|26.0027894|63.0505609|Turbat', '1793425|25.1479816|62.3254553|Gwadar', '1818672|25.264384|63.4723455|Pasni', '1817475|29.550001|66.0166996|Nushki', '1780577|28.8963483|64.4097124|Dalbandin', '1767066|26.4555|65.2312|Awaran', '1772320|26.2267783|66.3112626|Bela', '1818672|25.264384|63.4723455|Pasni', '1785359|25.1182299|66.72547951353864|Gadani', '1827895|29.5500097|67.8833398|Sibi', '1835249|30.3810473|67.7262144|Ziarat', '1794819|30.100492|67.9379629|Harnai', '1833211|28.1830764|68.0541183|Usta', '1828430|28.5181349|68.5435959|Sohbatpur', '1828430|28.5181349|68.5435959|Sohbatpur', '1818308|26.9616074|64.1153339|Panjgur', '1804028|27.8000135|66.6166537|Khuzdar', '1802845|28.5807325|65.4207071|Kharan', '1832642|26.0027894|63.0505609|Turbat', '1793425|25.1479816|62.3254553|Gwadar', '1818672|25.264384|63.4723455|Pasni', '1817475|29.550001|66.0166996|Nushki', '1780577|28.8963483|64.4097124|Dalbandin', '1778138|30.915948|66.4631051|Chaman', '1829359|28.4945421|66.264015|Surab', '1778138|30.915948|66.4631051|Chaman', '1780577|28.8963483|64.4097124|Dalbandin', '1769472|32.9857007|70.6036017|Bannu', '1781869|31.827527|70.9090919|Dera', '1794594|33.527996|71.0575407|Hangu', '1804508|33.5967144|71.4399944|Kohat', '1807381|32.6056744|70.9113526|Lakki', '1811172|34.1937969|72.0451467|Mardan', '1812591|34.7725022|72.3606728|Mingora', '1817229|34.0155606|71.981283|Nowshera', '1818989|34.0123846|71.5787458|Peshawar', '1829523|34.2215152|72.1025761|Swabi', '1829532|35.23247495|72.51163496074679|Swat', '1825652|34.2146534|71.5559253|Shabqadar', '1778510|35.1460298|72.0126208|Upper', '1800818|33.1160464|71.0950863|Karak', '1807381|32.6056744|70.9113526|Lakki', '1809805|34.5730269|71.9318872|Malakand', '1810977|34.3286855|73.1993125|Mansehra', '1811172|34.1937969|72.0451467|Mardan', '1812591|34.7725022|72.3606728|Mingora', '1817229|34.0155606|71.981283|Nowshera', '1817760|32.1044327|70.9706664|Paharpur', '1818989|34.0123846|71.5787458|Peshawar', '1823549|34.759|72.3570094|Saidu', '1825652|34.2146534|71.5559253|Shabqadar', '1829523|34.2215152|72.1025761|Swabi', '1832264|33.9909477|72.2878566|Tordher', '1778510|35.1460298|72.0126208|Upper', '1778510|35.1460298|72.0126208|Upper']
                number=f'+9230{random8()}'
            r_chouse=random.choice(data)
            city_id=r_chouse.split('|')[0]
            latitude=r_chouse.split('|')[1]
            longitude=r_chouse.split('|')[2]
            street=r_chouse.split('|')[3].lower()
            name=str(f"{rc(names_fast)} {rc(last_names)}")
            
            alphabet='abcdefghijklmnopqrstuvwxyz'
            username=f"{rc(name.split(' ')).lower()}{random.choice(alphabet)}{random.randint(1,9999)}{random.choice(alphabet)}{rc(name.split(' ')).lower()}{random.choice(alphabet)}{rc(name.split(' ')).lower()}{random.choice(street)}{random.randint(1,9999)}"
            store_number=str( random1_3())
            params = {
                        'access_token': token,
                    }
            data_c_p = {
                '__activeScenarioIDs': '[]',
                '__activeScenarios': '[]',
                '__interactionsMetadata': '[]',
                '_reqName': 'object:page/locations',
                '_reqSrc': 'LocationManagerUtils',
                'always_open': 'false',
                'differently_open_offerings': '{}',
                'full_hours': '{"schedule":null,"type":"always open"}',
                'id': page_id,
                'ignore_warnings': 'true',
                'is_franchise': 'false',
                'locale': 'en_US',
                'location': '{"city_id":%s,"latitude":"%s","longitude":"%s","street":"%s","zip":"10%s"}'%(city_id,latitude,longitude,street,str(random1_3())),
                'method': 'post',
                'page_username': username,
                'permanent_status': 'open',
                'permanently_closed': 'false',
                'phone': number,
                'pickup_options': '["curbside","in_store"]',
                'place_topics': '["1072337919501155","1772749966301591","114682585623877"]',
                'pretty': '0',
                'price_range': '$$$',
                'store_location_descriptor':'' ,#username,
                'store_name': name,
                'store_number':store_number,
                'suppress_http_code': '1',
                'temporary_status': 'operating_as_usual',
                }
            response = requests.post(
                f'https://graph.facebook.com/v16.0/{page_id}/locations',
                params=params,
                cookies={"cookie":coki},
                headers=headers_busness,
                data=data_c_p,
            )
            try:
                pagiii=response.json()["id"]
                open('datapage_bd.txt','a').write(str(f'{city_id}|{latitude}|{longitude}|{street}\n'))
                pageid=uidxx(pagiii)
                print(mahdilinx())
                total_p.append(pageid)
                print(f'[{LI_WHITE}{len(total_p)}] {LI_CYAN}Page Create Done : {LI_YELLOW}{pageid}')
                
                cookie_page=coki+'i_user='+pageid
                open('cookies.txt','a').write(str(f'{cookie_page}\n'))
                post_link='https://www.facebook.com/bk4human/posts/pfbid0RnEWZEcuKz6Hxke4N3Y6Ce4yPFsnZcNqWY9pbPWj8xhWqdMqRXchcVXYoeNBwHswl'
                comyext=random.choice(['Love❤️','Just awesome ❤️','good'])
                #commenting(post_link,cookie_page,comyext)
                #time.sleep(.1)
                r_id='478547315650144'
                sendreactio(cookie_page,pageid,post_link,r_id)
                if 'y' in pp_cng:
                    cok=cookie_page
                    p_id=pageid
                    change_profile(p_id,cok)
                time.sleep(.1)
                #telete()
            except:
                if 'Error validating access token' in response.text:
                    chake_cooke()
                
                if 'You’ve been temporarily blocked' in response.json()['error']['message']:
                    print("Blocking in progress")
                #You’ve been temporarily blocked from using it
                else:pass#print(response.json())
        except:
            chake_cooke()
        #=============[Following]==============
    def following(cookie_page,pageid,ter_id):
        cookies_page={'cookie':cookie_page}
        try:
            use_link=f'https://www.facebook.com/{ter_id}'
            headers_global['user-agent'] = W_ueragnt()
            req=bs(sec.get(use_link,headers=headers_global,cookies=cookies_page).content,'html.parser')
            data = {
                'av':re.search('__user=(.*?)&',str(req)).group(1),
                'dpr':re.search('"pr":(.*?),',str(req)).group(1),
                'fb_dtsg':re.search('"DTSGInitialData",\[\],{"token":"(.*?)"}',str(req)).group(1),
                'jazoest':re.search('&jazoest=(.*?)"',str(req)).group(1),
                'lsd':re.search('"LSD",\[\],{"token":"(.*?)"}',str(req)).group(1),
                'fb_api_caller_class': 'RelayModern',
                'fb_api_req_friendly_name': 'CometUserFollowMutation',
                'variables': '{"input":{"attribution_id_v2":"ProfileCometTimelineListViewRoot.react,comet.profile.timeline.list,unexpected,1697029698469,483995,190055527696468,;SearchCometGlobalSearchDefaultTabRoot.react,comet.search_results.default_tab,tap_search_bar,1697029691379,420407,391724414624676,","is_tracking_encrypted":false,"subscribe_location":"PROFILE","subscribee_id":%s,"tracking":null,"actor_id":%s,"client_mutation_id":"3"},"scale":1}'%(ter_id,pageid),
                'server_timestamps': 'true',
                'doc_id': '6586385648082210',
            }
            headers_grapql['user-agent'] = W_ueragnt()
            response = requests.post('https://www.facebook.com/api/graphql/', cookies=cookies_page, headers=headers_grapql, data=data)
            if response.status_code == 200:
                done.append(pageid)
                responsex=response.json()
                datax=responsex["data"]['actor_subscribe']['subscribee']['__typename']
                print(f'{LI_WHITE}{LI_GREEN}Follow Done  :{LI_WHITE} {ter_id} ')
            else:pass
        except:pass


    #-----------------comment -----------------------------
    def commenting(post_link,cookie_page,comyext):
        cookies_page={'cookie':cookie_page}
        try:
            headers_global['user-agent'] = W_ueragnt()
            req = requests.get(post_link, headers=headers_global,cookies=cookies_page,).text
            muid=re.search('__user=(.*?)&',str(req)).group(1)
            sessionID=re.search('"sessionID":"(.*?)"',str(req)).group(1)
            feedback_id=re.search('"feedback_id":"(Z.*?)"',str(req)).group(1)
            clientID=re.search('"clientID":"(.*?)"',str(req)).group(1)
            accountKey=re.search('"accountKey":"(.*?)"',str(req)).group(1)
            data = {
                'av':muid,
                'dpr':re.search('"pr":(.*?),',str(req)).group(1),
                'fb_dtsg':re.search('"DTSGInitialData",\[\],{"token":"(.*?)"}',str(req)).group(1),
                'jazoest':re.search('&jazoest=(.*?)"',str(req)).group(1),
                'lsd':re.search('"LSD",\[\],{"token":"(.*?)"}',str(req)).group(1),
                'fb_api_caller_class': 'RelayModern',
                'fb_api_req_friendly_name': 'useCometUFICreateCommentMutation',
                'variables': '{"feedLocation":"COMET_MEDIA_VIEWER","feedbackSource":65,"groupID":null,"input":{"client_mutation_id":"1","actor_id":"%s","attachments":null,"feedback_id":"%s","formatting_style":null,"message":{"ranges":[],"text":"%s"},"attribution_id_v2":"CometPhotoRoot.react,comet.mediaviewer.photo,unexpected,1697343259529,123268,,;ProfileCometTimelineListViewRoot.react,comet.profile.timeline.list,via_cold_start,1697343201354,572078,250100865708545,12#15#301","vod_video_timestamp":null,"is_tracking_encrypted":true,"tracking":[],"feedback_source":"MEDIA_VIEWER","idempotence_token":"client:%s","session_id":"%s"},"inviteShortLinkKey":null,"renderLocation":null,"scale":1,"useDefaultActor":false,"focusCommentID":null}'%(muid,feedback_id,comyext,clientID,sessionID),
                'server_timestamps': 'true',
                'doc_id': '24744926578428064',
            }
            headers_grapql['user-agent'] =  W_ueragnt()
            response = requests.post('https://www.facebook.com/api/graphql/', cookies=cookies_page, headers=headers_grapql, data=data)
            if response.status_code == 200:
                done.append(muid)
                #print(f'{LI_WHITE}{LI_WHITE}Comment Done :{LI_YELLOW} {muid} | {LI_WHITE}{comyext} ')

            else:
                pass
        except:pass
    #------------------reaction------------------------------------------
    def sendreactio(cookie_page,pageid,use_link,r_id):
        cookies_page={'cookie':cookie_page}
        try:
            headers_global['user-agent'] = W_ueragnt()
            req = requests.get(use_link,cookies=cookies_page,headers=headers_global,).text
            muid=re.search('__user=(.*?)&',str(req)).group(1)
            sessionID=re.search('"sessionID":"(.*?)"',str(req)).group(1)
            feedback_id=re.search('"feedback_id":"(Z.*?)"',str(req)).group(1)
            data = {
                'av':muid,
                'dpr':re.search('"pr":(.*?),',str(req)).group(1),
                'fb_dtsg':re.search('"DTSGInitialData",\[\],{"token":"(.*?)"}',str(req)).group(1),
                'jazoest':re.search('&jazoest=(.*?)"',str(req)).group(1),
                'lsd':re.search('"LSD",\[\],{"token":"(.*?)"}',str(req)).group(1),
                'fb_api_caller_class': 'RelayModern',
                'fb_api_req_friendly_name': 'CometUFIFeedbackReactMutation',
                'variables': '{"input":{"attribution_id_v2":"CometPhotoRoot.react,comet.mediaviewer.photo,via_cold_start,1697230439389,933649,,","feedback_id":"%s","feedback_reaction_id":"%s","feedback_source":"MEDIA_VIEWER","is_tracking_encrypted":true,"tracking":[],"session_id":"%s","actor_id":"%s","client_mutation_id":"4"},"useDefaultActor":false,"scale":1}'%(feedback_id,r_id,sessionID,muid),
                'server_timestamps': 'true',
                'doc_id': '6623712531077310',
            }
            headers_grapql['user-agent'] = W_ueragnt()
            response = requests.post('https://www.facebook.com/api/graphql/', cookies=cookies_page, headers=headers_grapql, data=data)
            if response.status_code == 200:
                done.append(pageid)
                #print(f'{LI_WHITE}{LI_GREEN}Reaction Done  From :{LI_WHITE} {pageid} ')
            else:
                pass
        except:pass
    def change_profile(p_id,cok):
        def main_update_page():
            try:
                photos_f=requests.get('https://raw.githubusercontent.com/Shuvo-BBHH/cnt/main/AUTO_PAGE_CREATE/photoslink.txt').text.splitlines()
                p_photos_link=random.choice(photos_f)
                c_photos_link=random.choice(photos_f)
                pp = {'file':('image.jpg', urllib.request.urlopen(p_photos_link).read())}
                ps = {'file':('image.jpg', urllib.request.urlopen(c_photos_link).read())}
                sort_update_page(pp, ps)
            except:
                pp = {'file':('image.jpg', urllib.request.urlopen('https://i.pinimg.com/736x/cc/02/64/cc0264ee6d8d787cc0fe7035728c7bd9.jpg').read())}
                ps = {'file':('image.jpg', urllib.request.urlopen('https://user-images.githubusercontent.com/98658558/256292121-d9d10743-b2dd-4dd7-857e-a3354296bdb2.png').read())}
                sort_update_page(pp, ps)
        def sort_update_page(pp,ps):
            try:
                r = requests.Session()
                req = bs(r.get('https://www.facebook.com/profile.php', headers=headers_global, cookies={'cookie': cok}).content, 'html.parser')
                usr = re.search('__user=(.*?)&', str(req)).group(1)
                hst = re.search('"haste_session":"(.*?)",', str(req)).group(1)
                rev = re.search('{"rev":(.*?)}', str(req)).group(1)
                hsi = re.search('"hsi":"(.*?)",', str(req)).group(1)
                dts = re.search('"DTSGInitialData",\[\],{"token":"(.*?)"', str(req)).group(1)
                jzt = re.search('&jazoest=(.*?)",', str(req)).group(1)
                lsd = re.search('"LSD",\[\],{"token":"(.*?)"', str(req)).group(1)
                spr = re.search('"__spin_r":(.*?),', str(req)).group(1)
                spt = re.search('"__spin_t":(.*?),', str(req)).group(1)
                dat = {'profile_id': usr, 'photo_source': 57, 'av': usr, '__user': usr, '__a': '1', '__hs': hst,
                    'dpr': '1.5', '__ccg': 'EXCELLENT', '__rev': rev, '__hsi': hsi, '__comet_req': '15',
                    'fb_dtsg': dts, 'jazoest': jzt, 'lsd': lsd, '__spin_b': 'trunk', '__spin_r': spr,
                    '__spin_t': spt}
                pp_s = profile_pic(r, usr, cok, dat, pp)
                ps_s = cover_pic(r, usr, cok, dat, ps)
                print('%s -%s Update Profile\n   - %s Update Cover\n' % (LI_GREEN,pp_s, ps_s))
                #print('[ %s ] - %s Update Profile\n   - %s Update Cover\n' % (p_id, pp_s, ps_s))
            except Exception as e:
                print('[ %s ]\n   - Error, Something Went Wrong\n   - %s\n' % (p_id, e))

        def profile_pic(r, usr, cok, dat, fot):
            pos = r.post('https://www.facebook.com/profile/picture/upload/', data=dat, files=fot, cookies={'cookie': cok},
                        allow_redirects=True).text
            idf = re.search('"fbid":"(.*?)"', str(pos)).group(1)
            var = {"input": {"attribution_id_v2": "ProfileCometTimelineListViewRoot.react,comet.profile.timeline.list,unexpected,1691995795397,606186,190055527696468,;ProfileCometTimelineListViewRoot.react,comet.profile.timeline.list,via_cold_start,1691995566176,267870,190055527696468,",
                            "caption": "", "existing_photo_id": idf, "expiration_time": None, "profile_id": usr,
                            "profile_pic_method": "EXISTING", "profile_pic_source": "TIMELINE",
                            "scaled_crop_rect": {"height": 1, "width": 1, "x": 0, "y": 0}, "skip_cropping": True,
                            "actor_id": usr, "client_mutation_id": "2"},
                "isPage": False, "isProfile": True, "sectionToken": "UNKNOWN", "collectionToken": "UNKNOWN", "scale": 1.5}
            dat.update({'fb_api_caller_class': 'RelayModern', 'fb_api_req_friendly_name': 'ProfileCometProfilePictureSetMutation',
                        'server_timestamps': True, 'doc_id': '6809797452364179', 'variables': json.dumps(var)})
            pos = r.post('https://www.facebook.com/api/graphql/', data=dat, cookies={'cookie': cok}, allow_redirects=True).text
            if '"profilePhoto":{"url"' in str(pos):
                return 'Success'
            else:
                return 'Failed'

        def cover_pic(r, usr, cok, dat, fot):
            pos = r.post('https://www.facebook.com/profile/cover/comet_upload/', data=dat, files=fot, cookies={'cookie': cok},
                        allow_redirects=True).text
            idf = re.search('"fbid":"(.*?)"', str(pos)).group(1)
            var = {"input": {"attribution_id_v2": "ProfileCometTimelineListViewRoot.react,comet.profile.timeline.list,via_cold_start,1691996321249,689114,190055527696468,",
                            "cover_photo_id": idf, "focus": {"x": 0.5, "y": 0.49894996734679936}, "target_user_id": usr,
                            "actor_id": usr, "client_mutation_id": "1"}, "scale": 1.5, "contextualProfileContext": None}
            dat.update({'fb_api_caller_class': 'RelayModern', 'fb_api_req_friendly_name': 'ProfileCometCoverPhotoUpdateMutation',
                        'server_timestamps': True, 'doc_id': '6098388686937277', 'variables': json.dumps(var)})
            pos = r.post('https://www.facebook.com/api/graphql/', data=dat, cookies={'cookie': cok}, allow_redirects=True).text
            if '"cover_photo":{"focus"' in str(pos):
                return 'Success'
            else:
                return 'Failed'
        main_update_page()
    clear()
    print(logo)
    print(f'{LI_CYAN}User Name : {LI_BLUE}{name_id}')
    print(f'{LI_WHITE}Page Name {LI_MAGENTA}{name_page}')
    with ThreadPoolExecutor(max_workers=100) as sub:
        while True:sub.submit(create_page)
    
    # while True:
    #       create_page()
#====================================================================
#def aproval():
main()
