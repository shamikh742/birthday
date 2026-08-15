from flask import Flask, render_template

app = Flask(__name__)

# Page 1: Magical Candle Page
@app.route('/')
def candle():
    return render_template('candle.html')

# Page 2: Luxurious Realistic Cake Page
@app.route('/cake')
def cake():
    friend_name = "Bestie"
    return render_template('cake.html', name=friend_name)

# Page 3: Heartfelt Detailed Letter Page
@app.route('/letter')
def letter():
    friend_name = "Bestie"
    sender_name = "Aapka Sab Se Pyaara Dost"
    
    # Detailed & Beautiful Long Letter Text
    letter_text = [
        "Salgirah BOHAT BOHAT Mubarak Ho! ✨",
        
        "Zindagi mein bohat se log aate hain aur chale jaate hain, lekin kuch log aapki rooh ka hissa ban jaate hain. Aap mere liye bilkul wahi dost hain—ek aisi naimat jiska shukriya main har roz bhi ada karoon toh kam hai.",
        
        "Main dua karta hoon ke yeh naya saal aapki zindagi mein beshumaar khushiyan, sachhi muskurahatein, aur har woh kamyabi le kar aaye jiske aap haqdaar hain. Aap jab bhi kisi mushkil se guzrein, toh yeh yaad rakhein ke aap ke andar ek bohot bari taaqat hai aur aap kabhi akele nahi hain.",
        
        "Aapki hansi, aapka pagalpan, aapka har waqt sath dena, aur har choti baat par support karna—yeh sab baatein meri zindagi ko bohat haseen banati hain. Hamesha aise hi chamakte raho, logon ki zindagi mein roshni bikhairte raho aur kabhi bhi apni yeh masoomiyat mat khona.",
        
        "Thank you so much for being you and for making this world a much better place just by existing. May all your dreams come true this year!"
    ]
    
    return render_template(
        'letter.html', 
        name=friend_name, 
        sender=sender_name, 
        paragraphs=letter_text
    )

if __name__ == '__main__':
    app.run(debug=True)