STYLES = """
<style>
:root { color-scheme: light; }
.stApp { background: #f3f6f8; color: #172b3b; }
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stToolbar"] { visibility: hidden; }
.block-container { max-width: 1320px; padding: 2rem 3rem 3.5rem; }
[data-testid="stVerticalBlock"] { gap: 1rem; }
[data-testid="stHorizontalBlock"] { gap: 1.25rem; }
.topbar { display: flex; justify-content: space-between; align-items: center; border-bottom: 1px solid #dce4e9; padding-bottom: 1.3rem; margin-bottom: .4rem; gap: 1rem; }
.brand { display: flex; align-items: center; gap: .75rem; }
.brand-mark { display: flex; align-items: center; justify-content: center; width: 39px; height: 39px; border-radius: 10px; color: #fff; background: #174c70; font-size: 15px; font-weight: 800; letter-spacing: -.05em; }
.brand-name { color: #142c3c; font-size: 16px; font-weight: 750; line-height: 1.15; }
.brand-sub { color: #647987; font-size: 11px; letter-spacing: .1em; text-transform: uppercase; margin-top: 4px; }
.top-status { color: #536c7b; background: #e7eef2; border: 1px solid #d7e2e8; border-radius: 999px; padding: .38rem .7rem; font-size: 12px; font-weight: 650; white-space: nowrap; }
.eyebrow { color: #276080; font-size: 12px; font-weight: 750; letter-spacing: .13em; text-transform: uppercase; margin: 1.25rem 0 .6rem; }
.hero-title { color: #132c3c; font-size: clamp(2rem, 3.2vw, 2.85rem); font-weight: 750; line-height: 1.1; letter-spacing: -.04em; margin: 0 0 .65rem; }
.hero-copy { color: #5d7180; font-size: 15px; line-height: 1.6; max-width: 650px; margin: 0 0 .6rem; }
.section-label { color: #6a7e8b; font-size: 11px; font-weight: 750; letter-spacing: .12em; text-transform: uppercase; margin: .3rem 0 .5rem; }
.card-heading { color: #173347; font-size: 19px; font-weight: 700; letter-spacing: -.02em; margin-bottom: .35rem; }
.card-copy { color: #617582; font-size: 14px; line-height: 1.55; margin-bottom: .5rem; }
.small-note { color: #637987; font-size: 13px; line-height: 1.55; }
.panel-kicker { color: #718693; font-size: 11px; letter-spacing: .11em; font-weight: 700; text-transform: uppercase; }
.result-heading { color: #18374a; font-size: 19px; font-weight: 700; margin: .25rem 0 .3rem; }
.legend { display: flex; flex-wrap: wrap; gap: 1.2rem; color: #607683; font-size: 13px; margin: .6rem 0; }
.legend span { display: flex; align-items: center; gap: .45rem; }
.dot { width: 9px; height: 9px; border-radius: 50%; display: inline-block; }
.green { background: #2a9a60; } .red { background: #df514c; }
.safety { border-top: 1px solid #dce4e9; margin-top: 1.1rem; padding-top: 1rem; color: #637987; font-size: 13px; line-height: 1.6; }
.safety strong { color: #2f4d5f; }
[data-testid="stVerticalBlockBorderWrapper"] > div { border-color: #e0e8ed; border-radius: 14px; background: #fff; padding: 1.35rem; }
[data-testid="stFileUploaderDropzone"] { background: #f5f9fb; border: 1px dashed #9bb8c9; border-radius: 10px; padding: 1.4rem 1rem; }
[data-testid="stFileUploaderDropzone"] button, [data-testid="stDownloadButton"] button { border: 1px solid #174c70; background: #174c70; color: #fff; border-radius: 7px; font-weight: 650; }
[data-testid="stFileUploaderDropzone"] button:hover, [data-testid="stDownloadButton"] button:hover { background: #123b58; color: #fff; border-color: #123b58; }
[data-testid="stImage"] img { border-radius: 9px; }
[data-testid="stAlert"] { border-radius: 9px; }
[data-testid="stExpander"] { border: 1px solid #dce4e9; border-radius: 10px; background: #fff; }
@media (max-width: 700px) { .block-container { padding: 1.5rem 1rem 3rem; } .brand-sub { display: none; } .hero-title { font-size: 2rem; } }
</style>
"""
