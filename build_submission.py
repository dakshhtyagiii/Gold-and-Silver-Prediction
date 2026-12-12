from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import os

OUT_DIR = "/Users/dakshtyagi/.gemini/antigravity/scratch/gold-silver-forecasting"

def build_pdf():
    pdf_path = os.path.join(OUT_DIR, "Final_Project_Report_Daksh_Tyagi.pdf")
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        leftMargin=0.75 * inch,
        rightMargin=0.75 * inch,
        topMargin=0.75 * inch,
        bottomMargin=0.75 * inch,
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleCustom", parent=styles["Title"], fontSize=16, leading=20, spaceAfter=6, alignment=1
    )
    subtitle_style = ParagraphStyle(
        "SubtitleCustom", parent=styles["Normal"], fontSize=10.5, leading=14, spaceAfter=12, alignment=1, textColor=colors.HexColor("#333333")
    )
    h1_style = ParagraphStyle(
        "H1Custom", parent=styles["Heading2"], fontSize=12, leading=15, spaceBefore=10, spaceAfter=4, textColor=colors.HexColor("#1a365d")
    )
    body_style = ParagraphStyle(
        "BodyCustom", parent=styles["Normal"], fontSize=9.5, leading=13, spaceAfter=6, alignment=4
    )

    story = []
    story.append(Paragraph("Gold and Silver Price Forecasting:<br/>A Comparative Study of Classical and Advanced Time Series Models", title_style))
    story.append(Paragraph(
        "<b>Final Project Report — Time Series Analysis (CSET 369)</b><br/>"
        "Bennett University<br/>"
        "<b>Submitted by:</b> Daksh Tyagi (S24CSEU0847)<br/>"
        "<b>Mentor:</b> Uphar Singh | November 2026",
        subtitle_style
    ))

    sections = [
        ("Abstract",
         "This project forecasts monthly gold and silver futures prices and compares classical statistical models with advanced machine learning and deep learning approaches on identical data. The dataset covers 130 monthly average closing prices (January 2016 – October 2026, USD per troy ounce), split chronologically into 120 training months (through December 2025) and a 10-month test window covering 2026 to date. Classical models from the previous phase (Holt-Winters, the ARIMA/SARIMA family, ARIMAX/SARIMAX with the other metal as an exogenous input, and VARIMA) are benchmarked against LSTM and GRU recurrent networks, a PatchTST-style transformer, XGBoost, Prophet, an AR(1)-GARCH(1,1) volatility model, and a VAR on log returns. Because the 2026 test window follows the peak of the 2025–26 rally, trend-extrapolating models overshoot and simple persistence becomes the hardest benchmark: for gold, the naive forecast is best (MAPE 6.39%) with the tuned PatchTST transformer the best advanced model (9.55%); for silver, tuned PatchTST leads outright (11.97%), ahead of naive persistence (12.44%). Modeling stationary log returns still improves most advanced models (silver PatchTST 55.0% to 12.0% MAPE), though it can overshoot after a regime break."),
        ("I. Introduction",
         "Gold and silver are among the most actively traded commodities, serving as investment assets, inflation hedges, and industrial inputs. Accurate price forecasts support portfolio allocation, risk management, and trading decisions, yet precious-metal prices are driven by a mixture of trend, volatility clustering, and sudden macroeconomic shocks, making them a demanding forecasting problem. Earlier phases of this project explored the data (Phase 1) and applied classical time series models (Phase 2): exponential smoothing, the ARIMA/SARIMA family, exogenous-regressor variants exploiting the gold-silver relationship, and VARIMA. This final phase extends the work to advanced machine learning (ML) and deep learning (DL) techniques—LSTM, GRU, a PatchTST-style transformer, XGBoost, Prophet, AR-GARCH, and VAR—tunes them at a basic level, and performs a controlled comparative analysis against the classical baseline on the same train/test split."),
        ("II. Literature Review",
         "Classical forecasting rests on Box and Jenkins' ARIMA methodology [2], which models stationary series through autoregressive and moving-average components after differencing; Holt-Winters exponential smoothing extends this with explicit level, trend, and seasonal components. Engle [3] introduced ARCH and Bollerslev [4] its generalization GARCH, the standard tools for volatility clustering in financial returns, while Sims' vector autoregression (VAR) [10] remains the reference for jointly modeling interrelated series such as gold and silver. Among ML/DL approaches, Hochreiter and Schmidhuber's LSTM [5] and the GRU of Cho et al. [6] capture long-range temporal dependencies with gated recurrent units. Chen and Guestrin's XGBoost [7] is a strong baseline for tabulated lag features, Taylor and Letham's Prophet [8] offers an interpretable additive decomposition, and Nie et al.'s PatchTST [9] showed that transformers applied to patches of a series rival or exceed recurrent models. This project addresses the gap of comparing both families on one dataset under one identical chronological split and evaluation protocol."),
        ("III. Dataset Description and Preprocessing",
         "The dataset contains monthly average closing prices of COMEX gold (GC=F) and silver (SI=F) futures [1], from January 2016 to October 2026: 130 rows and 3 columns (date, gold, silver), in USD per troy ounce. There are no missing values; preprocessing consists of sorting by date, verifying a regular monthly frequency, and splitting chronologically into 120 training months (2016-01 to 2025-12) and 10 test months (2026-01 to 2026-10). Phase 2 diagnostics showed price levels are non-stationary (ADF p = 0.97 for gold, 0.998 for silver), while log returns are stationary (ADF p < 0.001). The 2026 test window begins right after the peak of the sharp 2025–26 rally in both metals and contains the subsequent correction."),
        ("IV. Methodology",
         "All models are fit on the 120-month training window only and forecast the 10 test months recursively where applicable. Classical models include Holt-Winters (additive trend and seasonality), AR/MA/ARMA on differences, ARIMA(1,1,1) with drift, SARIMA(1,1,1)(1,0,1,12), ARIMAX/SARIMAX using the other metal's train-only forecast as an exogenous input, VARIMA(1,1,1), and a naive last-value baseline. Advanced models include: (a) LSTM and (b) GRU networks (hidden size tuned over {16, 32, 64}) on 12-month windows; (c) a PatchTST-style transformer embedding six 4-month patches of a 24-month window with a 2-layer encoder (d_model tuned over {16, 32}); (d) XGBoost on 12 lag features plus rolling means; (e) Prophet; (f) AR(1)-GARCH(1,1) on log returns; and (g) VAR on log returns with lag order chosen by AIC. The central tuning step is modeling stationary log returns instead of raw price levels and reconstructing the price path by cumulative exponentiation, with hyperparameters selected on the last 12 training months. Evaluation uses RMSE, MAE, and MAPE in Python (statsmodels, PyTorch, XGBoost, Prophet, arch)."),
    ]

    for heading, text in sections:
        story.append(Paragraph(heading, h1_style))
        story.append(Paragraph(text, body_style))

    story.append(Paragraph("V. Results and Discussion", h1_style))
    story.append(Paragraph("Table I and Table II summarize the 10-month 2026 test metrics ranked by MAPE (%).", body_style))

    gold_data = [
        ["Model", "RMSE", "MAE", "MAPE %"],
        ["Naive (last value)", "358.87", "298.43", "6.39"],
        ["VARIMA(1,1,1) gold+silver*", "383.24", "329.01", "7.14"],
        ["MA(1) on diff", "374.13", "336.73", "7.52"],
        ["AR(2) on diff", "409.17", "364.12", "8.22"],
        ["VAR(1) on log returns", "410.13", "373.60", "8.26"],
        ["AR(1)-GARCH(1,1)", "457.95", "405.95", "9.19"],
        ["PatchTST (Transformer)", "486.24", "418.04", "9.55"],
        ["Prophet", "577.01", "465.94", "9.96"],
        ["GRU (log returns)", "566.82", "474.86", "10.81"],
        ["LSTM (log returns)", "733.30", "636.08", "14.53"],
        ["ARIMAX(1,1,1)+silver (fcst exog)", "757.49", "640.46", "14.72"],
        ["ARIMA(1,1,1) drift", "831.30", "692.75", "15.96"],
        ["Holt-Winters add trend+seas", "1010.37", "828.88", "19.15"],
        ["XGBoost (log returns)", "1099.04", "875.20", "20.25"],
    ]
    t1 = Table(gold_data, colWidths=[2.8*inch, 1.0*inch, 1.0*inch, 1.0*inch])
    t1.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a365d")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
    ]))
    story.append(t1)
    story.append(Paragraph("<i>TABLE I. Gold: test metrics by model (10-month 2026 holdout), ranked by MAPE. *EstimationWarning.</i>", body_style))
    story.append(Spacer(1, 6))

    silver_data = [
        ["Model", "RMSE", "MAE", "MAPE %"],
        ["PatchTST (Transformer)", "11.94", "9.28", "11.97"],
        ["Naive (last value)", "12.41", "9.64", "12.44"],
        ["VARIMA(1,1,1) gold+silver*", "11.21", "9.98", "13.96"],
        ["MA(1) on diff", "11.37", "10.28", "14.53"],
        ["AR(1)-GARCH(1,1)", "11.91", "10.69", "15.25"],
        ["VAR(1) on log returns", "12.46", "11.27", "16.06"],
        ["LSTM (log returns)", "13.14", "11.64", "16.63"],
        ["AR(2) on diff", "15.01", "12.43", "18.65"],
        ["ARIMAX(1,1,1)+gold (fcst exog)", "19.73", "16.28", "24.79"],
        ["Prophet", "30.36", "27.92", "37.38"],
        ["ARIMA(1,1,1) drift", "30.01", "25.08", "38.48"],
        ["Holt-Winters add trend+seas", "36.78", "30.44", "46.93"],
        ["XGBoost (log returns)", "90.73", "70.36", "110.25"],
    ]
    t2 = Table(silver_data, colWidths=[2.8*inch, 1.0*inch, 1.0*inch, 1.0*inch])
    t2.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a365d")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("ALIGN", (1, 0), (-1, -1), "RIGHT"),
    ]))
    story.append(t2)
    story.append(Paragraph("<i>TABLE II. Silver: test metrics by model (10-month 2026 holdout), ranked by MAPE.</i>", body_style))

    tail_sections = [
        ("VI. Limitations, Challenges and Future Scope",
         "Limitations: (i) a single chronological split—the 10-month 2026 test window sits right after a regime peak; (ii) only 120 monthly training observations, which is small for deep learning; (iii) price history only, without macro drivers (real rates, USD index, ETF flows); and (iv) trend-extrapolating models overshoot the 2026 correction. Future scope includes rolling-origin cross-validation, multivariate models with macro exogenous variables, prediction intervals, and weekly/daily data for larger sample sizes."),
        ("VII. Conclusion",
         "This project implemented and compared ten classical and seven advanced forecasting models for monthly gold and silver prices under one protocol (120-month train, 10-month 2026 test). For gold, naive persistence is best (6.39% MAPE) as prices correct from the rally peak, with PatchTST the best advanced model (9.55%). For silver, tuned PatchTST leads outright (11.97%), ahead of naive persistence (12.44%). Modeling stationary log returns remains the largest lever for ML/DL models, though target choice should follow data characteristics."),
        ("References",
         "[1] Yahoo Finance chart API, COMEX GC=F and SI=F futures, accessed Oct. 2026.<br/>"
         "[2] G. E. P. Box, G. M. Jenkins and G. C. Reinsel, Time Series Analysis: Forecasting and Control, 5th ed., Wiley, 2015.<br/>"
         "[3] R. F. Engle, 'Autoregressive conditional heteroscedasticity,' Econometrica, vol. 50, no. 4, pp. 987–1007, 1982.<br/>"
         "[4] T. Bollerslev, 'Generalized autoregressive conditional heteroskedasticity,' J. Econometrics, vol. 31, no. 3, pp. 307–327, 1986.<br/>"
         "[5] S. Hochreiter and J. Schmidhuber, 'Long short-term memory,' Neural Computation, vol. 9, no. 8, pp. 1735–1780, 1997.<br/>"
         "[6] K. Cho et al., 'Learning phrase representations using RNN encoder-decoder,' Proc. EMNLP, 2014, pp. 1724–1734.<br/>"
         "[7] T. Chen and C. Guestrin, 'XGBoost: A scalable tree boosting system,' Proc. ACM SIGKDD, 2016, pp. 785–794.<br/>"
         "[8] S. J. Taylor and B. Letham, 'Forecasting at scale,' The American Statistician, vol. 72, no. 1, pp. 37–45, 2018.<br/>"
         "[9] Y. Nie et al., 'A time series is worth 64 words: Long-term forecasting with transformers,' Proc. ICLR, 2023.<br/>"
         "[10] C. A. Sims, 'Macroeconomics and reality,' Econometrica, vol. 48, no. 1, pp. 1–48, 1980.")
    ]
    for heading, text in tail_sections:
        story.append(Paragraph(heading, h1_style))
        story.append(Paragraph(text, body_style))

    doc.build(story)
    print("Generated:", pdf_path)


def build_pptx():
    pptx_path = os.path.join(OUT_DIR, "Presentation_Slides_Daksh_Tyagi.pptx")
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    def add_slide(title_text, bullets):
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        title = slide.shapes.title
        title.text = title_text
        title.text_frame.paragraphs[0].font.size = Pt(30)
        title.text_frame.paragraphs[0].font.bold = True
        title.text_frame.paragraphs[0].font.color.rgb = RGBColor(0x1A, 0x36, 0x5D)
        body = slide.placeholders[1].text_frame
        body.clear()
        for i, b in enumerate(bullets):
            p = body.paragraphs[0] if i == 0 else body.add_paragraph()
            p.text = b
            p.font.size = Pt(18)
            p.space_after = Pt(10)

    # Slide 1: Title
    s0 = prs.slides.add_slide(prs.slide_layouts[0])
    s0.shapes.title.text = "Gold and Silver Price Forecasting:\nClassical vs Advanced Models"
    s0.placeholders[1].text = (
        "Time Series Analysis (CSET 369) · Bennett University\n"
        "Daksh Tyagi · S24CSEU0847\n"
        "Mentor: Uphar Singh"
    )

    add_slide("1. Problem Overview", [
        "Forecast monthly COMEX gold (GC=F) and silver (SI=F) futures prices.",
        "Compare classical statistical models (Phase 2) against advanced ML/DL models (Phase 3).",
        "Evaluate all models on an identical, leakage-free 10-month 2026 holdout window.",
        "Metrics: RMSE, MAE, and MAPE (%)."
    ])
    add_slide("2. Dataset Summary & Preprocessing", [
        "130 monthly average closing prices (Jan 2016 – Oct 2026), USD/troy oz.",
        "Chronological split: 120 train months (Jan 2016 – Dec 2025) / 10 test months (Jan – Oct 2026).",
        "Price levels are non-stationary (ADF p = 0.97 gold, 0.998 silver).",
        "Log returns are stationary (ADF p < 0.001) — used for ML/DL tuning."
    ])
    add_slide("3. Phase 2 Recap (Classical Models)", [
        "Holt-Winters with additive trend and seasonality.",
        "ARIMA / SARIMA family; AR/MA/ARMA on first differences.",
        "ARIMAX / SARIMAX with the other metal's train-only forecast as exogenous input.",
        "VARIMA(1,1,1) on gold + silver; Naive last-value baseline."
    ])
    add_slide("4. Advanced Models Used (Phase 3)", [
        "LSTM & GRU recurrent networks (PyTorch, 12-month input windows).",
        "PatchTST-style Transformer (24-month window in six 4-month patches, 2-layer encoder).",
        "XGBoost on 12 lag features + rolling means.",
        "Prophet, AR(1)-GARCH(1,1), and VAR(1) on log returns.",
        "Tuning: forecasting stationary log returns instead of raw price levels."
    ])
    add_slide("5. Comparative Results (2026 Test Window)", [
        "Gold (ranked by MAPE): Naive (6.39%), VARIMA (7.14%), MA(1) on diff (7.52%), PatchTST (9.55%), Prophet (9.96%), GRU (10.81%), LSTM (14.53%), Holt-Winters (19.15%).",
        "Silver (ranked by MAPE): PatchTST (11.97%), Naive (12.44%), VARIMA (13.96%), MA(1) on diff (14.53%), AR(1)-GARCH(1,1) (15.25%), LSTM (16.63%), Holt-Winters (46.93%).",
        "Log-return tuning cut PatchTST MAPE from 23.3% -> 9.6% (gold) and 55.0% -> 12.0% (silver)."
    ])
    add_slide("6. Key Insights", [
        "The 2026 test window follows the 2025–26 rally peak (post-peak correction).",
        "Trend-extrapolating models (Holt-Winters, SARIMA, ARIMA) overshoot the correction.",
        "Simple persistence (Naive) and PatchTST track the regime shift best.",
        "Target choice (levels vs log returns) is itself a hyperparameter."
    ])
    add_slide("7. Challenges and Limitations", [
        "Single chronological split: 10-month 2026 window sits right after a regime break.",
        "Small sample size: 120 monthly training points is limited for deep learning.",
        "Price history only: macro drivers (real rates, USD index, ETF flows) not included.",
        "Future scope: rolling-origin CV, macro exogenous variables, weekly/daily data."
    ])
    add_slide("8. Conclusion", [
        "Compared 10 classical and 7 advanced models on identical data.",
        "Gold: Naive persistence leads (6.39% MAPE); PatchTST is best advanced model (9.55%).",
        "Silver: Tuned PatchTST leads outright (11.97% MAPE), ahead of Naive (12.44%).",
        "Daksh Tyagi · S24CSEU0847 · Bennett University"
    ])

    prs.save(pptx_path)
    print("Generated:", pptx_path)


if __name__ == "__main__":
    build_pdf()
    build_pptx()
