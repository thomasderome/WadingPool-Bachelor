import json

string = """
Bugün sabah erken uyandım çünkü güneş gökyüzünde parlıyordu.
Kahvaltıda peynirli ekmek ve bir bardak süt yedim.
Evden çıkıp yakındaki nehre yürüdüm.
Kuşların neşeli cıvıltısı havayı dolduruyordu.
Yolda rengarenk çiçekler gördüm.
Çayırlar yemyeşil ve güneş altında sakin görünüyordu.
Birkaç inek tarlada yavaşça otluyordu.
Eski bir ağacın altına oturdum ve biraz dinlendim.
Rüzgar hafifçe yaprakları sallıyor ve yüzümü serinletiyordu.
Yanımdan geçen bir köpek neşeyle havladı.
Doğanın güzelliğini fotoğraflamaya çalıştım.
Sonra nehir kenarında küçük bir piknik yaptım.
Suyun üzeri güneş ışığında parlıyordu.
Çocuklar nehir kenarında oynayıp gülüyorlardı.
Bir kitap okudum ve sessizliğin tadını çıkardım.
Öğleden sonra eve geri döndüm.
Temiz hava beni çok rahatlatmıştı.
Akşam yemeğini hazırladım ve yedim.
Güneş battıktan sonra yıldızları izledim.
Bugün çok huzurlu ve güzel bir gündü, unutmayacağım.
"""

def count_letter_in_text(string: str) -> dict:
    result = {}
    alph = "abcdefghijklmnopqrstuvwxyz"

    for letter in string.lower():
        if alph.find(letter) != -1:
            number = result.get(letter)
            result.update({letter: number+1 if number else 1})

    return result

def accurancy_letter(all_data: dict) -> dict:
    total = sum(_ for _ in all_data.values())
    frequency = {}

    for data in all_data.items():
        frequency.update({data[0]: data[1]*100/total})

    return frequency

def detect_language(frequency: dict) -> tuple:
    with open('letter_frequency_traite.json', 'r') as f:
        frequency_language = json.load(f)
        f.close()
    
    result_by_language = {}
    for language in frequency_language:
        temp=[]
        for letter in frequency_language[language].items():
            get_freq = frequency.get(letter[0])

            if get_freq:
                ecart=get_freq-letter[1]
            else:
                ecart=-letter[1]
            
            temp.append(ecart**2)
        
        result_by_language.update({language: sum(temp)})
        temp_final = None

        for result in result_by_language.items():
            if temp_final is None:
                temp_final=result
            elif temp_final[1] > result[1]:
                temp_final=result

    return temp_final

print(detect_language(accurancy_letter(count_letter_in_text(string=string))))
