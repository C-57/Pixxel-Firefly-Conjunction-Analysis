from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, HRFlowable
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
import os

doc = SimpleDocTemplate(
    "SSA_Conjunction_Analysis_Report.pdf",
    pagesize=A4,
    rightMargin=2*cm, leftMargin=2*cm,
    topMargin=2*cm, bottomMargin=2*cm
)

styles = getSampleStyleSheet()

# Custom styles
title_style = ParagraphStyle('Title', parent=styles['Title'],
    fontSize=20, textColor=colors.HexColor('#0a0a2e'),
    spaceAfter=6, alignment=TA_CENTER)

subtitle_style = ParagraphStyle('Subtitle', parent=styles['Normal'],
    fontSize=11, textColor=colors.HexColor('#444444'),
    spaceAfter=4, alignment=TA_CENTER)

section_style = ParagraphStyle('Section', parent=styles['Heading2'],
    fontSize=13, textColor=colors.HexColor('#0a0a2e'),
    spaceBefore=14, spaceAfter=6)

body_style = ParagraphStyle('Body', parent=styles['Normal'],
    fontSize=10, leading=14, alignment=TA_JUSTIFY,
    textColor=colors.HexColor('#222222'))

finding_style = ParagraphStyle('Finding', parent=styles['Normal'],
    fontSize=10, leading=14,
    textColor=colors.HexColor('#222222'),
    leftIndent=10)

story = []

# Title
story.append(Spacer(1, 0.5*cm))
story.append(Paragraph("Space Situational Awareness", title_style))
story.append(Paragraph("Conjunction Analysis Report", title_style))
story.append(Spacer(1, 0.3*cm))
story.append(Paragraph("Pixxel Firefly Constellation & ISRO Cartosat-3", subtitle_style))
story.append(Paragraph("Analysis Period: 20 March 2026 – 27 March 2026", subtitle_style))
story.append(Paragraph("Prepared by: Clement Davis", subtitle_style))
story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#0a0a2e')))
story.append(Spacer(1, 0.4*cm))

# 1. Executive Summary
story.append(Paragraph("1. Executive Summary", section_style))
story.append(Paragraph(
    "This report presents a 7-day conjunction analysis of four active satellites operating "
    "in Sun-Synchronous Orbit (SSO): Pixxel's Firefly-1, Firefly-2, and Firefly-3 (NORAD IDs: 62701, 62704, 62710) "
    "and ISRO's Cartosat-3 (NORAD ID: 44804). Orbital data was sourced from Space-Track.org using live "
    "Two-Line Element (TLE) sets. Propagation was performed using NASA GMAT with a RungeKutta89 integrator. "
    "Distance analysis and conjunction detection were performed using Python.",
    body_style))
story.append(Spacer(1, 0.3*cm))
story.append(Paragraph(
    "Key finding: No conjunction risk was identified between the Firefly constellation and Cartosat-3 "
    "during the analysis period (minimum separation ~106km). However, intra-constellation analysis "
    "revealed Firefly-2 and Firefly-3 operating at a minimum separation of 3.65km — consistent with "
    "intentional formation flying but requiring continuous monitoring.",
    body_style))

# 2. Satellites Analysed
story.append(Paragraph("2. Satellites Analysed", section_style))

sat_data = [
    ['Satellite', 'NORAD ID', 'Operator', 'Inclination', 'Altitude', 'Status'],
    ['Firefly-1', '62701', 'Pixxel (India)', '97.71°', '~590 km', 'Active'],
    ['Firefly-2', '62704', 'Pixxel (India)', '97.71°', '~590 km', 'Active'],
    ['Firefly-3', '62710', 'Pixxel (India)', '97.71°', '~590 km', 'Active'],
    ['Cartosat-3', '44804', 'ISRO (India)', '97.44°', '~508 km', 'Active'],
]

sat_table = Table(sat_data, colWidths=[3.2*cm, 2.2*cm, 3.5*cm, 2.5*cm, 2.5*cm, 2.5*cm])
sat_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0a0a2e')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#f5f5f5'), colors.white]),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cccccc')),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
]))
story.append(sat_table)

# 3. Methodology
story.append(Paragraph("3. Methodology", section_style))
story.append(Paragraph(
    "TLE data for all four satellites was retrieved from Space-Track.org on 20 March 2026. "
    "Orbits were propagated for 7 days using NASA GMAT R2025a with a RungeKutta89 numerical integrator. "
    "Position vectors (X, Y, Z) in the EarthMJ2000Eq inertial frame were exported at 60-second intervals "
    "for each satellite pair. Euclidean distance between satellite pairs was computed at each timestep using Python. "
    "Conjunction events were flagged at thresholds of 100km and 10km.",
    body_style))

# 4. Results
story.append(Paragraph("4. Conjunction Analysis Results", section_style))

results_data = [
    ['Satellite Pair', 'Closest Approach (km)', 'Time of Closest Approach', 'Events <100km', 'Events <10km'],
    ['Firefly-1 vs Cartosat-3', '106.23', '24 Mar 2026 03:52 UTC', '0', '0'],
    ['Firefly-2 vs Cartosat-3', '107.90', '24 Mar 2026 03:52 UTC', '0', '0'],
    ['Firefly-3 vs Cartosat-3', '111.27', '24 Mar 2026 03:52 UTC', '0', '0'],
    ['Firefly-1 vs Firefly-2', '8.54', '20 Mar 2026 05:15 UTC', '6484', '59'],
    ['Firefly-1 vs Firefly-3', '10.51', '27 Mar 2026 02:46 UTC', '6484', '0'],
    ['Firefly-2 vs Firefly-3', '3.65', '20 Mar 2026 04:25 UTC', '6484', '780'],
]

results_table = Table(results_data, colWidths=[4.5*cm, 3.5*cm, 4.5*cm, 2.5*cm, 2.5*cm])
results_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#0a0a2e')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
    ('FONTSIZE', (0,0), (-1,-1), 9),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#f5f5f5'), colors.white]),
    ('BACKGROUND', (0,4), (-1,6), colors.HexColor('#fff3f3')),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cccccc')),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
]))
story.append(results_table)
story.append(Spacer(1, 0.3*cm))
story.append(Paragraph(
    "* Rows highlighted in light red indicate intra-constellation pairs with elevated proximity events.",
    ParagraphStyle('note', parent=styles['Normal'], fontSize=8, textColor=colors.HexColor('#888888'))))

# 5. Plots
story.append(Paragraph("5. Separation Distance Plots", section_style))

plot_files = [
    ('F1_vs_C3.png', 'Figure 1: Firefly-1 vs Cartosat-3'),
    ('F2_vs_C3.png', 'Figure 2: Firefly-2 vs Cartosat-3'),
    ('F3_vs_C3.png', 'Figure 3: Firefly-3 vs Cartosat-3'),
    ('F1_vs_F2.png', 'Figure 4: Firefly-1 vs Firefly-2'),
    ('F1_vs_F3.png', 'Figure 5: Firefly-1 vs Firefly-3'),
    ('F2_vs_F3.png', 'Figure 6: Firefly-2 vs Firefly-3'),
]

for fname, caption in plot_files:
    if os.path.exists(fname):
        story.append(Image(fname, width=16*cm, height=5.5*cm))
        story.append(Paragraph(caption, ParagraphStyle('caption', parent=styles['Normal'],
            fontSize=9, textColor=colors.HexColor('#555555'), alignment=TA_CENTER)))
        story.append(Spacer(1, 0.3*cm))

# 6. Findings
story.append(Paragraph("6. Key Findings & Interpretation", section_style))
story.append(Paragraph("6.1 Firefly Constellation vs Cartosat-3", 
    ParagraphStyle('sub', parent=styles['Heading3'], fontSize=11, textColor=colors.HexColor('#333333'))))
story.append(Paragraph(
    "All three Firefly satellites maintain safe separation from Cartosat-3 throughout the analysis period. "
    "Minimum separations of 106–111km were recorded, with zero conjunction events below the 100km monitoring threshold. "
    "The periodic variation in separation distance reflects the natural drift between orbital planes as Earth rotates beneath both satellites.",
    body_style))

story.append(Spacer(1, 0.2*cm))
story.append(Paragraph("6.2 Intra-Constellation Analysis (Firefly-1, 2, 3)",
    ParagraphStyle('sub', parent=styles['Heading3'], fontSize=11, textColor=colors.HexColor('#333333'))))
story.append(Paragraph(
    "The Firefly constellation satellites operate in very close proximity — minimum separations of 3.65km (F2/F3), "
    "8.54km (F1/F2), and 10.51km (F1/F3) were recorded. This is consistent with intentional formation flying "
    "designed for coordinated hyperspectral imaging. However, at these separation distances, any unexpected "
    "maneuver deviation, thruster anomaly, or atmospheric drag variation could rapidly escalate collision risk. "
    "Continuous SSA monitoring of intra-constellation proximity is strongly recommended.",
    body_style))

# 7. Conclusion
story.append(Paragraph("7. Conclusion", section_style))
story.append(Paragraph(
    "This analysis demonstrates that as India's commercial space sector grows, the SSO corridor is becoming "
    "increasingly populated with assets from multiple operators. While cross-operator conjunction risk between "
    "Pixxel and ISRO assets remains low for this analysis period, the dense formation flying within the Firefly "
    "constellation highlights the importance of systematic, ongoing SSA monitoring for Indian satellite operators. "
    "Tools and methodologies demonstrated in this report provide a foundation for scalable conjunction analysis "
    "services tailored to the Indian space ecosystem.",
    body_style))

story.append(Spacer(1, 0.5*cm))
story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor('#cccccc')))
story.append(Spacer(1, 0.2*cm))
story.append(Paragraph(
    "Prepared by Clement Davis | Data Source: Space-Track.org | Tools: NASA GMAT R2025a, Python 3.13",
    ParagraphStyle('footer', parent=styles['Normal'], fontSize=8,
        textColor=colors.HexColor('#888888'), alignment=TA_CENTER)))

doc.build(story)
print("Report generated: SSA_Conjunction_Analysis_Report.pdf")