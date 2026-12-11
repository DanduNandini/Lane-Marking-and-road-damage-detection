from io import BytesIO
from pathlib import Path

import streamlit as st
from PIL import Image, UnidentifiedImageError

from detector import analyze_image
from styles import STYLES

st.set_page_config(page_title="Road Insight | Image Analyzer", layout="wide")
st.markdown(STYLES, unsafe_allow_html=True)
st.markdown("""
<div class="topbar">
  <div class="brand"><div class="brand-mark">RI</div><div><div class="brand-name">Road Insight</div><div class="brand-sub">Road image analysis</div></div></div>
  <div class="top-status">Prototype &nbsp; / &nbsp; Image analysis</div>
</div>
<div class="eyebrow">Image inspection workspace</div>
<h1 class="hero-title">A clearer view of the road.</h1>
<p class="hero-copy">Inspect an image for potential road damage and lane markings. Upload a photo to get started.</p>
""", unsafe_allow_html=True)


@st.cache_data(show_spinner=False, max_entries=5)
def cached_analysis(raw):
    return analyze_image(raw)


upload_column, preview_column = st.columns([1, 1.15], gap="large")
with upload_column:
    st.markdown('<div class="section-label">Image input</div>', unsafe_allow_html=True)
    with st.container(border=True):
        st.markdown('<div class="card-heading">Upload a road image</div><div class="card-copy">Choose a clear, forward-facing photo. Your analysis starts automatically.</div>', unsafe_allow_html=True)
        uploaded = st.file_uploader("Choose a road image", type=["jpg", "jpeg", "png", "bmp", "webp"], max_upload_size=20, label_visibility="collapsed")
        st.markdown('<div class="small-note">JPG, PNG, BMP or WEBP &nbsp;·&nbsp; Maximum 20 MB</div>', unsafe_allow_html=True)
        st.markdown('<div class="safety"><strong>Before you begin</strong><br>Use a well-lit image with the road in view. Images are processed by this app, not an external AI service.</div>', unsafe_allow_html=True)

with preview_column:
    st.markdown('<div class="section-label">Inspection preview</div>', unsafe_allow_html=True)
    with st.container(border=True):
        if uploaded is None:
            st.markdown('<div class="card-heading">Ready when you are</div><div class="card-copy">Your image and inspection results will appear here.</div>', unsafe_allow_html=True)
            st.image(str(Path(__file__).parent / "assets" / "road-header.png"), caption="Illustrative road image · not an analysis result", use_container_width=True)
        else:
            try:
                with st.spinner("Analyzing your image..."):
                    original, result, damage_count, lane_found = cached_analysis(uploaded.getvalue())
                st.markdown('<div class="card-heading">Annotated image</div><div class="card-copy">Review the highlighted areas alongside your original photo below.</div>', unsafe_allow_html=True)
                st.image(result, caption="Analysis result", use_container_width=True)
                st.markdown('<div class="legend"><span><i class="dot green"></i> Estimated lane markings</span><span><i class="dot red"></i> Possible damage</span></div>', unsafe_allow_html=True)
                buf = BytesIO()
                Image.fromarray(result).save(buf, format="PNG")
                st.download_button("Download annotated image", buf.getvalue(), "road_detection_result.png", "image/png", use_container_width=True)
            except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError) as error:
                st.error(f"Could not analyze this image: {error}")
                uploaded = None

if uploaded is not None:
    st.markdown('<div class="section-label">Inspection results</div>', unsafe_allow_html=True)
    lane_column, damage_column = st.columns(2)
    with lane_column:
        with st.container(border=True):
            st.markdown('<div class="panel-kicker">Lane markings</div>', unsafe_allow_html=True)
            if lane_found:
                st.markdown('<div class="result-heading">Lane estimated</div>', unsafe_allow_html=True)
                st.write("Green lines show estimated lane markings. Check the image; the estimate may be inaccurate.")
            else:
                st.markdown('<div class="result-heading">No reliable lane found</div>', unsafe_allow_html=True)
                st.write("The image cannot establish whether it is safe to cross.")
    with damage_column:
        with st.container(border=True):
            st.markdown('<div class="panel-kicker">Road surface</div>', unsafe_allow_html=True)
            if damage_count:
                st.markdown(f'<div class="result-heading">{damage_count} possible candidate(s)</div>', unsafe_allow_html=True)
                st.write("Red boxes mark dark patches, not confirmed potholes. Shadows and stains can look similar.")
            else:
                st.markdown('<div class="result-heading">No candidates found</div>', unsafe_allow_html=True)
                st.write("No dark damage candidates were found. This does not mean the road is undamaged.")
    with st.expander("View original image"):
        st.image(original, caption="Original uploaded image", use_container_width=True)

st.markdown('<div class="safety"><strong>Important:</strong> This is a prototype using image-processing heuristics, not a trained pothole detector. Results may be inaccurate or incomplete. Never use this tool for driving or to decide whether it is safe to cross.</div>', unsafe_allow_html=True)
with st.expander("How to interpret results"):
    st.write("Lane markings are estimates based on visible white or yellow lines. Dark patches may be damage, shadows, stains, or repairs. An unmarked road may have no detectable lane. Always visually verify the result.")
