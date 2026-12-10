from flask import Flask, render_template_string, request

app = Flask('__name__')

# JANASEVA - Government Scheme Awareness System

SECTORS = {
    "agriculture": "Agriculture",
    "education": "Education",
    "women": "Women's Welfare"
}

SCHEMES = [
    {
        "id": "pm-kisan",
        "sector": "agriculture",
        "name": "PM-KISAN Samman Nidhi Yojana",
        "year": "2018",
        "status": "Active - verify latest guidelines",
        "purpose": "To provide financial assistance to eligible farmer families.",
        "benefits": "Eligible farmers receive ₹6,000 annually in three instalments.",
        "documents": [
            "Aadhaar card - identity verification.",
            "Land records - to verify farmer and land details.",
            "Bank details - for benefit transfer.",
            "Mobile number - for communication."
        ],
        "link": "https://pmkisan.gov.in/"
    },
    {
        "id": "krishi-bhagya",
        "sector": "agriculture",
        "name": "Krishi Bhagya Scheme",
        "year": "2014-15",
        "status": "Verify current district-level implementation",
        "purpose": "To support rain-fed farmers through water conservation and irrigation.",
        "benefits": "Assistance for farm ponds, water storage and irrigation facilities.",
        "documents": [
            "Aadhaar card - identity verification.",
            "Land records - to verify agricultural land.",
            "Bank details - for eligible assistance.",
            "Farmer registration details - to identify the applicant."
        ],
        "link": "https://raitamitra.karnataka.gov.in/"
    },
    {
        "id": "fasal-bima",
        "sector": "agriculture",
        "name": "Pradhan Mantri Fasal Bima Yojana",
        "year": "2016",
        "status": "Active - verify latest guidelines",
        "purpose": "To protect farmers against eligible crop losses caused by natural calamities, pests and diseases.",
        "benefits": "Crop insurance coverage and financial compensation for eligible crop losses.",
        "documents": [
            "Aadhaar card - identity verification.",
            "Bank details - for insurance claim payment.",
            "Land records - to verify cultivation details.",
            "Crop declaration - to identify the insured crop."
        ],
        "link": "https://pmfby.gov.in/"
    },
    {
        "id": "krishi-sinchayee",
        "sector": "agriculture",
        "name": "Pradhan Mantri Krishi Sinchayee Yojana",
        "year": "2015",
        "status": "Continuing under approved components; verify",
        "purpose": "To improve irrigation facilities and promote efficient water use.",
        "benefits": "Supports irrigation development, water conservation and micro-irrigation.",
        "documents": [
            "Aadhaar card - identity verification.",
            "Land records - to verify agricultural land.",
            "Bank details - for eligible assistance.",
            "Farmer registration details - applicant identification."
        ],
        "link": "https://agriwelfare.gov.in/"
    },
    {
        "id": "farm-mechanization",
        "sector": "agriculture",
        "name": "Farm Mechanization Scheme",
        "year": "2014-15",
        "status": "Continuing under agricultural programmes; verify",
        "purpose": "To encourage modern agricultural machinery and reduce manual farming work.",
        "benefits": "Eligible farmers may receive subsidies or assistance for agricultural machinery.",
        "documents": [
            "Aadhaar card - identity verification.",
            "Land records - agricultural land verification.",
            "Bank details - for eligible assistance.",
            "Farmer registration details - applicant identification."
        ],
        "link": "https://agriwelfare.gov.in/"
    },
    {
        "id": "nmmss",
        "sector": "education",
        "name": "National Means-cum-Merit Scholarship Scheme",
        "year": "2008-09",
        "status": "Active - verify latest guidelines",
        "purpose": "To support talented students from economically weaker families.",
        "benefits": "₹12,000 per year for selected eligible students, subject to guidelines.",
        "documents": [
            "Aadhaar card - identity verification.",
            "Income certificate - to verify family income.",
            "Marks card - to verify academic performance.",
            "Bank details - for scholarship transfer.",
            "School records - to verify student details."
        ],
        "link": "https://scholarships.gov.in/"
    },
    {
        "id": "pm-shri",
        "sector": "education",
        "name": "PM SHRI Schools Scheme",
        "year": "2022",
        "status": "Active - verify latest guidelines",
        "purpose": "To develop selected schools with modern facilities and improve education quality.",
        "benefits": "Improved infrastructure, digital learning, laboratories and learning environments.",
        "documents": [
            "Student identification details - to identify the student.",
            "School admission records - to verify enrolment."
        ],
        "link": "https://pmshrischools.education.gov.in/"
    },
    {
        "id": "samagra-shiksha",
        "sector": "education",
        "name": "Samagra Shiksha Abhiyan",
        "year": "2018",
        "status": "Active - verify latest guidelines",
        "purpose": "To improve school education from pre-primary to Class XII.",
        "benefits": "Supports school infrastructure, teacher training, digital and inclusive education.",
        "documents": [
            "Student identification details - to identify the student.",
            "School enrolment records - to verify admission.",
            "Other documents - depending on the applicable benefit."
        ],
        "link": "https://www.education.gov.in/"
    },
    {
        "id": "ullas",
        "sector": "education",
        "name": "ULLAS Scheme",
        "year": "2022",
        "status": "Within approved programme period; verify",
        "purpose": "To provide literacy and basic education to adults.",
        "benefits": "Basic literacy, numeracy, digital literacy and financial literacy.",
        "documents": [
            "Basic identification details - learner identification.",
            "Age details - to verify learner information.",
            "Learner registration information - programme registration."
        ],
        "link": "https://ullas.education.gov.in/"
    },
    {
        "id": "ssp",
        "sector": "education",
        "name": "Karnataka State Scholarship Portal (SSP)",
        "year": "Common scholarship platform",
        "status": "Active - check application windows",
        "purpose": "To provide a common platform for eligible Karnataka government scholarships.",
        "benefits": "Access to eligible pre-matric, post-matric and other educational assistance.",
        "documents": [
            "Aadhaar card - identity verification.",
            "Caste certificate - where applicable for eligibility.",
            "Income certificate - income verification.",
            "Marks card - academic details.",
            "Bank details - scholarship transfer.",
            "Admission records - to verify student enrolment."
        ],
        "link": "https://ssp.postmatric.karnataka.gov.in/"
    },
    {
        "id": "gruha-lakshmi",
        "sector": "women",
        "name": "Gruha Lakshmi Scheme",
        "year": "2023",
        "status": "Active - verify latest beneficiary and payment information",
        "purpose": "To provide financial assistance to eligible women household heads in Karnataka.",
        "benefits": "₹2,000 per month for eligible beneficiaries.",
        "documents": [
            "Aadhaar card - identity verification.",
            "Ration card - household details.",
            "Bank details - for assistance transfer.",
            "Mobile number - for communication."
        ],
        "link": "https://www.karnataka.gov.in/"
    },
    {
        "id": "shakti",
        "sector": "women",
        "name": "Shakti Scheme",
        "year": "2023",
        "status": "Active - verify applicable travel rules",
        "purpose": "To provide free bus travel facilities to eligible women and transgender persons in Karnataka.",
        "benefits": "Free travel on specified eligible state-run non-premium bus services.",
        "documents": [
            "Accepted government photo identity - passenger identification.",
            "Karnataka domicile proof - to verify applicable eligibility."
        ],
        "link": "https://www.karnataka.gov.in/"
    },
    {
        "id": "udyogini",
        "sector": "women",
        "name": "Udyogini Scheme",
        "year": "1997-98",
        "status": "Subject to current programme guidelines and availability",
        "purpose": "To encourage women to start small businesses and become financially independent.",
        "benefits": "Financial assistance and subsidy support for eligible self-employment activities.",
        "documents": [
            "Aadhaar card - identity verification.",
            "Income certificate - income eligibility.",
            "Residence proof - address verification.",
            "Bank details - for eligible assistance.",
            "Business project details - to explain the proposed business."
        ],
        "link": "https://www.karnataka.gov.in/"
    },
    {
        "id": "stree-shakti",
        "sector": "women",
        "name": "Stree Shakti Scheme",
        "year": "2000–01",
        "status": "Continuing programme - verify current benefits",
        "purpose": "To improve rural women's social and economic conditions through Self-Help Groups.",
        "benefits": "Encourages savings, group activities, financial support and income generation.",
        "documents": [
            "Aadhaar details - member identification.",
            "SHG membership records - to verify group membership.",
            "Group registration details - group identification.",
            "Bank details - for eligible group transactions."
        ],
        "link": "https://wcd.gov.in/"
    },
    {
        "id": "matru-vandana",
        "sector": "women",
        "name": "Pradhan Mantri Matru Vandana Yojana",
        "year": "2017",
        "status": "Active under applicable guidelines - verify",
        "purpose": "To provide maternity-related financial assistance to eligible pregnant and lactating women.",
        "benefits": "₹5,000 for the first eligible child and ₹6,000 for the second child if the second child is a girl, subject to conditions.",
        "documents": [
            "Aadhaar card - identity verification.",
            "MCP card - maternal and child health records.",
            "Bank details - for eligible assistance transfer.",
            "Mobile number - for communication.",
            "Eligibility proof - to verify scheme conditions."
        ],
        "link": "https://pmmvy.wcd.gov.in/"
    }
]


HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>JANASEVA | Government Scheme Awareness</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            margin: 0;
            font-family: Arial, sans-serif;
            background: #f3f6f5;
            color: #24332e;
        }

        header {
            background: #075b46;
            color: white;
            padding: 22px 7%;
        }

        header h1 {
            margin: 0;
            font-size: 30px;
            letter-spacing: 1px;
        }

        header p {
            margin-bottom: 0;
            color: #d8eee5;
        }

        nav {
            background: #064735;
            padding: 13px 7%;
        }

        nav a {
            color: white;
            text-decoration: none;
            margin-right: 25px;
            font-weight: bold;
        }

        .hero {
            padding: 55px 8%;
            background: linear-gradient(120deg, #e0f2e9, #f7fbf8);
        }

        .hero h2 {
            color: #075b46;
            font-size: 34px;
            margin-bottom: 12px;
        }

        .hero p {
            max-width: 750px;
            line-height: 1.7;
            font-size: 17px;
        }

        .container {
            padding: 35px 7%;
        }

        .section-title {
            color: #075b46;
            margin-bottom: 20px;
        }

        .sector-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
            gap: 20px;
        }

        .sector-card {
            background: white;
            padding: 25px;
            border-radius: 12px;
            border-top: 5px solid #0a8060;
            box-shadow: 0 3px 12px #00000010;
        }

        .sector-card h3 {
            color: #075b46;
        }

        .sector-card a, .scheme-card a, .back-link {
            display: inline-block;
            margin-top: 12px;
            padding: 10px 17px;
            background: #087b5b;
            color: white;
            text-decoration: none;
            border-radius: 6px;
        }

        .search-box {
            margin: 25px 0;
        }

        .search-box input {
            width: 70%;
            max-width: 500px;
            padding: 13px;
            border: 1px solid #bdcfc7;
            border-radius: 6px;
            font-size: 15px;
        }

        .search-box button {
            padding: 13px 20px;
            background: #075b46;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }

        .scheme-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
            gap: 20px;
        }

        .scheme-card {
            background: white;
            padding: 22px;
            border-radius: 12px;
            box-shadow: 0 3px 12px #00000010;
        }

        .scheme-card h3 {
            color: #075b46;
            margin-top: 0;
        }

        .year {
            color: #777;
            font-size: 14px;
        }

        .status {
            background: #edf5ef;
            padding: 9px;
            border-radius: 6px;
            font-size: 13px;
            color: #246144;
        }

        .details {
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 3px 12px #00000010;
            line-height: 1.8;
        }

        .details h2 {
            color: #075b46;
        }

        .details h3 {
            color: #087b5b;
        }

        .details li {
            margin-bottom: 8px;
        }

        .notice {
            background: #fff4d9;
            padding: 15px;
            border-left: 4px solid #d99b21;
            border-radius: 5px;
            margin-top: 20px;
        }

        footer {
            background: #064735;
            color: white;
            text-align: center;
            padding: 25px;
            margin-top: 40px;
        }

        @media(max-width: 600px) {
            .hero h2 {
                font-size: 26px;
            }

            .search-box input {
                width: 100%;
                margin-bottom: 10px;
            }

            nav a {
                display: inline-block;
                margin: 6px;
            }
        }
    </style>
</head>

<body>

<header>
    <h1>JANASEVA</h1>
    <p>Government Scheme Awareness for Betterment of Livelihood</p>
</header>

<nav>
    <a href="/">Home</a>
    <a href="/sector/agriculture">Agriculture</a>
    <a href="/sector/education">Education</a>
    <a href="/sector/women">Women's Welfare</a>
</nav>

{% if page == "home" %}

<section class="hero">
    <h2>Know Your Government Schemes</h2>
    <p>
        JANASEVA is a centralized Government Scheme Awareness System
        designed to help rural people understand government schemes,
        their benefits, eligibility requirements and required documents.
        Explore schemes sector-wise and follow official government links
        for further information.
    </p>
</section>

<div class="container">
    <h2 class="section-title">Explore Government Schemes</h2>

    <div class="sector-grid">
        {% for key, value in sectors.items() %}
        <div class="sector-card">
            <h3>{{ value }}</h3>
            <p>Explore schemes, benefits and document information.</p>
            <a href="/sector/{{ key }}">Explore Schemes</a>
        </div>
        {% endfor %}
    </div>

    <h2 class="section-title" style="margin-top:40px;">Search for a Scheme</h2>

    <form class="search-box" action="/" method="get">
        <input type="text" name="q"
               placeholder="Search scheme name or sector..."
               value="{{ query }}">
        <button type="submit">Search</button>
    </form>

    {% if query %}
    <h3>Search Results</h3>
    {% if schemes %}
    <div class="scheme-grid">
        {% for item in schemes %}
        <div class="scheme-card">
            <h3>{{ item.name }}</h3>
            <p class="year">Year: {{ item.year }}</p>
            <p>{{ item.purpose }}</p>
            <a href="/scheme/{{ item.id }}">View Details</a>
        </div>
        {% endfor %}
    </div>
    {% else %}
    <p>No matching schemes found. Try another search.</p>
    {% endif %}
    {% endif %}
</div>

{% elif page == "sector" %}

<div class="container">
    <h2 class="section-title">{{ sector_name }} Schemes</h2>
    <p>Explore schemes available in this sector.</p>

    <div class="scheme-grid">
        {% for item in schemes %}
        <div class="scheme-card">
            <h3>{{ item.name }}</h3>
            <p class="year">Implementation Year: {{ item.year }}</p>
            <p>{{ item.purpose }}</p>
            <p class="status">{{ item.status }}</p>
            <a href="/scheme/{{ item.id }}">View Full Details</a>
        </div>
        {% endfor %}
    </div>

    <a class="back-link" href="/">Back to Home</a>
</div>

{% elif page == "detail" %}

<div class="container">
    <div class="details">
        <h2>{{ scheme.name }}</h2>

        <p><b>Sector:</b> {{ sectors[scheme.sector] }}</p>
        <p><b>Implementation Year:</b> {{ scheme.year }}</p>

        <h3>Purpose</h3>
        <p>{{ scheme.purpose }}</p>

        <h3>Benefits</h3>
        <p>{{ scheme.benefits }}</p>

        <h3>Required Documents and Their Purpose</h3>
        <ul>
            {% for document in scheme.documents %}
            <li>{{ document }}</li>
            {% endfor %}
        </ul>

        <h3>Current Status</h3>
        <p class="status">{{ scheme.status }}</p>

        <div class="notice">
            <b>Important:</b> Scheme information is provided for awareness.
            Eligibility, required documents, benefits and current status
            may change. Always confirm the latest rules with the official
            government portal or department before applying.
        </div>

        <a class="back-link" href="{{ scheme.link }}"
           target="_blank" rel="noopener noreferrer">
           Visit Official Website
        </a>

        <br>
        <a class="back-link" href="/sector/{{ scheme.sector }}">
           Back to {{ sectors[scheme.sector] }}
        </a>
    </div>
</div>

{% endif %}

<footer>
    <h3>JANASEVA</h3>
    <p>Government Scheme Awareness for Betterment of Livelihood</p>
    <p>Community Project | Computer Science & Engineering</p>
    <p>Cauvery Institute of Technology, Mandya | 2026–27</p>
</footer>

</body>
</html>
"""


@app.route("/")
def home():
    query = request.args.get("q", "").strip().lower()

    results = []

    if query:
        results = [
            scheme for scheme in SCHEMES
            if query in scheme["name"].lower()
            or query in scheme["sector"].lower()
            or query in scheme["purpose"].lower()
        ]

    return render_template_string(
        HTML,
        page="home",
        sectors=SECTORS,
        schemes=results,
        query=query
    )


@app.route("/sector/<sector_key>")
def sector(sector_key):
    if sector_key not in SECTORS:
        return "Sector not found", 404

    sector_schemes = [
        scheme for scheme in SCHEMES
        if scheme["sector"] == sector_key
    ]

    return render_template_string(
        HTML,
        page="sector",
        sectors=SECTORS,
        sector_name=SECTORS[sector_key],
        schemes=sector_schemes
    )


@app.route("/scheme/<scheme_id>")
def scheme_details(scheme_id):
    selected_scheme = next(
        (item for item in SCHEMES if item["id"] == scheme_id),
        None
    )

    if selected_scheme is None:
        return "Scheme not found", 404

    return render_template_string(
        HTML,
        page="detail",
        sectors=SECTORS,
        scheme=selected_scheme
    )


if __name__ == "__main__":
    app.run(debug=True)