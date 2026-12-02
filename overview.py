
from pathlib import Path
import base64
from html import escape
import streamlit as st

ASSETS = Path(__file__).resolve().parent / "assets"


def render_overview(summary, final):

    # ==================== CUSTOM CSS ====================

    st.html("""
    <style>

    .academic-hero {
        background: linear-gradient(120deg, #081e32, #144954 70%, #176b70);
        border: 1px solid #36717a;
        border-radius: 24px;
        padding: 46px;
        color: #ffffff;
        margin-bottom: 22px;
        box-shadow: 0 14px 35px #102d4020;
    }

    .academic-hero h1 {
        color: #ffffff !important;
        font-size: clamp(1.8rem, 3.5vw, 3rem);
        line-height: 1.18;
        margin: 15px 0;
        padding: 0;
    }

    .academic-hero p {
        color: #d4e6e9;
        margin: 0;
        line-height: 1.6;
    }

    .academic-kicker {
        color: #9de0d6;
        font-size: 12px;
        font-weight: 750;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    .academic-brand {
        font-size: 1.2rem;
        font-weight: 700;
        margin-top: 10px;
    }

    .academic-tags {
        display: flex;
        gap: 8px;
        flex-wrap: wrap;
        margin-top: 20px;
    }

    .academic-tags span {
        background: #ffffff12;
        border: 1px solid #ffffff30;
        border-radius: 8px;
        padding: 6px 12px;
        font-size: 13px;
    }

    .academic-grid {
        display: grid;
        grid-template-columns: 1.3fr 1fr;
        gap: 16px;
        margin: 12px 0 25px;
    }

    .academic-card {
        background: #ffffff;
        color: #142c40;
        border: 1px solid #dce5ea;
        border-radius: 18px;
        padding: 22px;
        box-shadow: 0 6px 18px #102d4009;
    }

    .academic-card h3 {
        color: #142c40 !important;
        font-size: 1.15rem;
        margin: 8px 0 13px;
        padding: 0;
    }

    .academic-card p {
        color: #486170;
        margin: 6px 0;
        font-size: .94rem;
    }

    .academic-card strong {
        color: #142c40;
    }

    .academic-detail {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px;
        margin-top: 16px;
    }

    .academic-detail > div {
        border-top: 1px solid #e1e9ed;
        padding-top: 8px;
    }

    .academic-label {
        color: #526b79;
        font-size: 11px;
        letter-spacing: 1px;
        text-transform: uppercase;
        font-weight: 700;
    }

    .academic-value {
        font-size: 15px;
        font-weight: 650;
        margin-top: 4px;
    }

    .academic-team {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 16px;
        margin: 12px 0 26px;
    }

    .academic-member {
        overflow: hidden;
        text-align: center;
        background: #ffffff;
        color: #142c40;
        border: 1px solid #dce5ea;
        border-radius: 20px;
        box-shadow: 0 8px 24px #102d400d;
        transition: transform .25s, box-shadow .25s;
    }

    .academic-member:hover {
        transform: translateY(-5px);
        box-shadow: 0 14px 30px #102d4020;
    }

    .academic-member img {
        width: 100%;
        height: 280px;
        object-fit: cover;
        object-position: center 30%;
        display: block;
    }

    .academic-photo-placeholder {
        height: 280px;
        display: grid;
        place-items: center;
        background: #e4eff1;
        color: #176b70;
        font-weight: 700;
        font-size: 2rem;
    }

    .academic-member-body {
        padding: 18px 10px;
    }

    .academic-member-body h3 {
        font-size: 1.02rem;
        color: #142c40 !important;
        margin: 4px 0;
        padding: 0;
    }

    .academic-member-body p {
        color: #526b79;
        margin: 5px 0;
    }

    .academic-member-body small {
        color: #176b70;
        font-weight: 700;
        letter-spacing: 1px;
        font-size: 11px;
    }

    .academic-footer {
        margin-top: 22px;
        background: #102d40;
        color: #d4e6e9;
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        font-size: 13px;
        line-height: 1.7;
    }

    .academic-footer strong {
        color: white;
    }

    @media(max-width: 760px) {
        .academic-grid,
        .academic-team {
            grid-template-columns: 1fr;
        }

        .academic-hero {
            padding: 22px;
        }

        .academic-member img {
            height: 300px;
        }
    }

    </style>
    """)

    # ==================== HERO SECTION ====================
    st.html("""
    <div class="academic-hero">
        <div class="academic-kicker">
            Academic Research Demonstration · Group 02
        </div>
        <div class="academic-brand">
            University of Asia Pacific
        </div>
        <p>Department of Computer Science and Engineering</p>
        <h1>
            How Few Labels Are Enough;
            Sample Section and Calibration Analysis of
            Few-Shot Bangla Text Classification
        </h1>
        <p>
            Bangla NLP Lab · Sentiment and Multi-Label
            Emotion Classification Demonstration
        </p>
        <div class="academic-tags">
            <span>CSE 414</span>
            <span>Machine Learning &amp; Deep Learning</span>
            <span>4th Year · 1st Semester</span>
            <span>Section A2</span>
            <span>Group 02</span>
        </div>
    </div>
    """.replace("\n", "").strip())
    st.html('<div class="site-nav"><a class="primary" href="#live-demo">Launch live demonstration →</a><a href="#results">Explore research results</a><a href="#team">Meet the team</a></div>')

    # ==================== ACADEMIC INFORMATION ====================

    st.subheader("Academic Information")

    st.html("""
    <div class="academic-grid">
        <div class="academic-card">
            <div class="academic-label">Course Information</div>

            <h3>Machine Learning &amp; Deep Learning</h3>

            <div class="academic-detail">

                <div>
                    <div class="academic-label">Course Code</div>
                    <div class="academic-value">CSE 414</div>
                </div>

                <div>
                    <div class="academic-label">Semester</div>
                    <div class="academic-value">
                        4th Year, 1st Semester
                    </div>
                </div>

                <div>
                    <div class="academic-label">Section</div>
                    <div class="academic-value">A2</div>
                </div>

                <div>
                    <div class="academic-label">Group</div>
                    <div class="academic-value">02</div>
                </div>

            </div>
        </div>

        <div class="academic-card">

            <div class="academic-label">Submitted To</div>

            <h3>Faria Zarin Subha</h3>

            <p><strong>Course Instructor</strong></p>

            <p>Department of Computer Science and Engineering</p>

            <p>University of Asia Pacific</p>

        </div>
    </div>
    """.replace("\n", ""))

    st.html('<div id="team"></div>')
    st.subheader("Meet the Research Team")
    st.caption("Submitted by · Group 02 · Section A2")
    render_team()

    # ==================== RESEARCH HIGHLIGHTS ====================

    st.subheader("Research Highlights")

    st.caption(
        "Recorded test metrics for the checkpoints "
        "used in this demonstration."
    )

    metrics = [
        (
            "Sentiment Accuracy",
            summary["sentiment_test_results"]["Accuracy"]
        ),
        (
            "Sentiment Macro F1",
            summary["sentiment_test_results"]["Macro F1"]
        ),
        (
            "Final Emotion Micro F1",
            final["micro_f1"]
        ),
        (
            "Final Emotion Macro F1",
            final["macro_f1"]
        )
    ]

    for col, (label, value) in zip(st.columns(4), metrics):
        col.metric(label, f"{value:.2%}")

    # ==================== PROJECT OVERVIEW ====================

    st.subheader("Project at a Glance")

    st.write(
        "Two saved BanglaBERT classifiers: weighted sentiment "
        "classification (SentNoB) and focal-loss multi-label "
        "emotion classification (EmoNoBa)."
    )

    st.html("""
    <div class="academic-grid">

        <div class="academic-card">

            <div class="academic-label">
                SentNoB · Single-label
            </div>

            <h3>Sentiment Pipeline</h3>

            <p>
                Bangla Text → Tokenizer → BanglaBERT → Softmax
            </p>

            <p>
                <strong>Positive / Neutral / Negative</strong>
            </p>

        </div>

        <div class="academic-card">

            <div class="academic-label">
                EmoNoBa · Multi-label
            </div>

            <h3>Emotion Pipeline</h3>

            <p>
                Bangla Text → Tokenizer → BanglaBERT →
                Sigmoid → Class-specific Thresholds
            </p>

            <p>
                <strong>Zero or More Emotions</strong>
            </p>

        </div>

    </div>
    """.replace("\n", ""))

    st.info(
        "Live prediction uses the corrected BanglaBERT_FINAL "
        "emotion checkpoint. Historical best Focal LR 3e-5 "
        "is reported separately; they are not the same experiment."
    )

    st.caption(
        "The saved results on this dashboard document sentiment "
        "and emotion classification. Few-shot sample selection "
        "and calibration experiments are not established by "
        "these displayed metrics."
    )

    # ==================== TECHNOLOGY STACK ====================

    st.subheader("Technology Stack")

    st.html("""
    <div style="
        display:flex;
        flex-wrap:wrap;
        gap:10px;
        margin-bottom:22px;
    ">

        <span style="background:#e4eff1;color:#176b70;
        padding:10px 16px;border-radius:10px;font-weight:600;">
            Python
        </span>

        <span style="background:#e4eff1;color:#176b70;
        padding:10px 16px;border-radius:10px;font-weight:600;">
            PyTorch
        </span>

        <span style="background:#e4eff1;color:#176b70;
        padding:10px 16px;border-radius:10px;font-weight:600;">
            BanglaBERT
        </span>

        <span style="background:#e4eff1;color:#176b70;
        padding:10px 16px;border-radius:10px;font-weight:600;">
            Hugging Face
        </span>

        <span style="background:#e4eff1;color:#176b70;
        padding:10px 16px;border-radius:10px;font-weight:600;">
            Streamlit
        </span>

        <span style="background:#e4eff1;color:#176b70;
        padding:10px 16px;border-radius:10px;font-weight:600;">
            Plotly
        </span>

        <span style="background:#e4eff1;color:#176b70;
        padding:10px 16px;border-radius:10px;font-weight:600;">
            Pandas
        </span>

    </div>
    """.replace("\n", ""))



def render_team():
    members = [
        (
            "Hamdil Hasan Partho",
            "23101040",
            "hamdil.jpeg"
        ),
        (
            "Sumaya Akter Lima",
            "23101041",
            "lima.jpeg"
        ),
        (
            "Md. Jamshed Alam Sefat",
            "23101055",
            "sefat.jpeg"
        )
    ]

    cards = []

    for name, sid, file in members:

        path = ASSETS / file

        if not path.is_file():
            path = next((ASSETS / (path.stem + ext) for ext in (".jpg", ".webp", ".png") if (ASSETS / (path.stem + ext)).is_file()), path)

        if path.is_file():
            mime = {".webp": "image/webp", ".png": "image/png"}.get(path.suffix.lower(), "image/jpeg")
            image_data = base64.b64encode(
                path.read_bytes()
            ).decode("utf-8")

            photo = (
                f'<img src="data:{mime};base64,{image_data}" '
                f'alt="{escape(name)}">'
            )

        else:
            initials = "".join(
                word[0] for word in name.split()
            )

            photo = (
                '<div class="academic-photo-placeholder">'
                f'{escape(initials)}'
                '</div>'
            )

        card = (
            '<div class="academic-member">'
            f'{photo}'
            '<div class="academic-member-body">'
            '<small>RESEARCH TEAM</small>'
            f'<h3>{escape(name)}</h3>'
            f'<p>Student ID: {escape(sid)}</p>'
            '</div>'
            '</div>'
        )

        cards.append(card)

    st.html(
        '<div class="academic-team">'
        + "".join(cards)
        + '</div>'
    )

def render_footer():
    st.html("""
    <div class="academic-footer">

        <strong>Bangla NLP Lab · Group 02</strong>

        <br>

        University of Asia Pacific

        <br>

        Department of Computer Science and Engineering

        <br>

        CSE 414 — Machine Learning &amp; Deep Learning

    </div>
    """.replace("\n", ""))
