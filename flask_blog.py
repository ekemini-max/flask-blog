from flask import Flask,render_template,url_for
from forms import RegistrationForm,LoginForm
app = Flask(__name__)

app.config['SECRET_KEY'] = 'a1b2c3d4e5f6g7h8i9j0'

posts =[
{
    "id": 4,
    "author": "John Doe",
    "title": "I Quit My $220k Google Job to Build a Blog in Public (Here’s What Happened After 90 Days)",
    "date": "November 18, 2025",
    "category": "Career",
    "excerpt": "I walked away from FAANG money, started writing openly about every dollar I made (and lost), and accidentally built a six-figure audience. This is the raw truth nobody talks about.",
    "content": """
    Three months ago I did something most engineers call career suicide:
            Quit Google (L6, total comp ~$220k)
            Started a public revenue dashboard (yes, every single dollar visible)
            Committed to writing 3× per week, no matter what
    

    Month 1: Pure Panic
    Revenue: $0
    My imposter syndrome was louder than my smoke detector.

    Month 2: The First $1,247
    A tiny Notion template went viral on Twitter. I cried in the grocery store when the Stripe notification hit.

    Month 3 (today): $31,428 in revenue
    Current products:
    
            NextJS SaaS Boilerplate → $19k
            Indie Hacker Notion Bundle → $8k
            Sponsorships & consulting → $4k
    

    Moral of the story? Your salary is a ceiling disguised as security. The internet pays in public.

    If you’re scared to hit “publish” — that’s the sign it’s worth publishing.

    
    """
},
{
    "id": 5,
    "author": "Jane Smith",
    "title": "I Reverse-Engineered ChatGPT’s Memory and Built a Personal AI That Actually Remembers Me",
    "date": "December 1, 2025",
    "category": "AI",
    "excerpt": "After 400+ conversations, I got tired of repeating “I have a dog named Pickles.” So I built MemoryGPT — an open-source layer that gives any LLM perfect long-term memory. Here’s how.",
    "content": """
    <p>Every time I opened ChatGPT:</p>
    <blockquote>“Hi! I’m Jane. I work at a climate-tech startup, I have a beagle named Pickles, and I’m learning Rust.”</blockquote>

    400 conversations later, I snapped.

    The Breakthrough
    I discovered that ChatGPT (and most LLMs) have no persistent memory by design. So I built a simple middleware layer:

        Vector database (Chroma)
        Automatic fact extraction with function calling
        Dynamic prompt injection before every message
    

    Example in action:
    Day 40 with Pickles:
    Me: “How should I discipline Pickles?”
    MemoryGPT: “Last month you told me he’s 3 years old and responds well to positive reinforcement with freeze-dried liver treats. Have you tried the ‘place’ command yet?”

    My jaw dropped.

    It’s now open source 28k stars in 2 weeks.

        We’re entering the era of <strong>personal</strong> AI. Not assistants that forget you every session — AIs that grow with you.

    Pickles approves.
    """
}
] 


@app.route('/')
@app.route("/home")
def home():
    return render_template('home.html', posts=posts)

@app.route('/about')
def about():
    return render_template('about.html', title='About')


@app.route('/register',methods =['GET','POST'])
def register():
    form = RegistrationForm()
    return render_template('register.html', title='Register', form=form)    


@app.route('/login')
def login():
    form = LoginForm()
    return render_template('login.html', title='Login', form=form)    


if __name__ == '__main__':
    app.run(debug=True)
