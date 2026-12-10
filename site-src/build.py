#!/usr/bin/env python3
"""Builds the extra website pages into docs/ (GitHub Pages serves docs/).

Run from the repo root:  python3 site-src/build.py
Edit the page text in this file, the legal .txt files next to it, or release-notes.json
(copy the newest one from the app repo's build/ folder before running).
"""
import html
import json
import os
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'docs')
REL = 'https://github.com/braydendolph/console-connect-releases/releases/latest/download/'
ISSUES = 'https://github.com/braydendolph/console-connect-releases/issues/new/choose'

# Fill these in once they exist. Until then the Buy buttons go to the pricing notice.
BUY_ONCE = ''      # Polar checkout link for Pro (one-time)
BUY_MONTHLY = ''   # Polar checkout link for Pro (monthly)
SUPPORT = ''       # support email address
LAUNCH_SPOTS = 100 # launch price ($7.99 instead of $8.99) for this many subscribers; set to 0 to end it

NAV = [('index.html#features', 'Features'), ('pricing.html', 'Pricing'), ('help.html', 'Help'), ('changelog.html', "What's new")]


def page(name, title, desc, body, active=''):
    nav = ''.join(
        '<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == active else '', t) for h, t in NAV
    )
    support = ('<a href="mailto:%s">Support</a>' % SUPPORT) if SUPPORT else '<a href="help.html#contact">Support</a>'
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="img/favicon.svg?v=5" type="image/svg+xml">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/icon.svg" alt="">Rackside</a>
    <nav aria-label="Pages">{nav}</nav>
    <a class="btn accent" href="index.html#download">Download</a>
  </div>
</header>
<main id="top">
{body}
</main>
<footer>
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/icon.svg" alt="">Rackside</a>
    <span>Made by Brayden Dolph</span>
    <nav aria-label="Links"><a href="pricing.html">Pricing</a><a href="help.html">Help</a><a href="changelog.html">What's new</a>{support}<a href="terms.html">Terms and refunds</a><a href="privacy.html">Privacy</a><a href="eula.html">License agreement</a><a href="press.html">Press</a></nav>
  </div>
</footer>
</body>
</html>
"""
    with open(os.path.join(OUT, name), 'w', encoding='utf-8') as f:
        f.write(doc)


def head(caption, h1, lead):
    return f"""<section class="page-head"><div class="wrap"><span class="caption">{caption}</span><h1 style="margin-top:10px">{h1}</h1><p class="lead">{lead}</p></div></section>"""


def band(inner, alt=False, id_=''):
    return f"""<section class="band{' alt' if alt else ''}"{f' id="{id_}"' if id_ else ''} style="padding-block:48px"><div class="wrap">{inner}</div></section>"""


def buy(link, label, cls='btn accent'):
    if link:
        return f'<a class="{cls}" href="{link}" rel="noopener">{label}</a>'
    return f'<a class="{cls}" href="#soon">{label}</a>'


# ------------------------------------------------------------------ pricing
if LAUNCH_SPOTS:
    MONTHLY_PRICE = '$7.99 <small>a month</small> <s class="was" aria-label="regular price">$8.99</s>'
    LAUNCH_BADGE = '<span class="launch-badge">Launch price</span>'
    LAUNCH_NOTE = f'<p class="launch-note">For the first {LAUNCH_SPOTS} subscribers, locked in for as long as you stay subscribed. After that, Pro monthly is $8.99.</p>'
    LAUNCH_FAQ = f"<details><summary>What's the launch price?</summary><p>The first {LAUNCH_SPOTS} people to subscribe pay $7.99 a month instead of $8.99, and keep that price for as long as they stay subscribed.</p></details>"
else:
    MONTHLY_PRICE, LAUNCH_BADGE, LAUNCH_NOTE, LAUNCH_FAQ = '$8.99 <small>a month</small>', '', '', ''
pricing = head('Pricing', 'Free for consoles. Pro for running a network.',
               'Everything you need to get onto a device is free, forever. Rackside Pro adds the tools that save hours across many devices. Try every Pro feature free for 14 days, no card needed.')
pricing += band(f"""
<div class="plans">
  <div class="plan">
    <h3>Free</h3><div class="price">$0</div>
    <ul><li>Serial, USB-C, SSH, Telnet and SFTP</li><li>Finds your console cable automatically</li><li>Tabs, split panes and broadcast typing</li><li>XMODEM and TFTP transfers</li><li>Ping, traceroute, DNS, port check, find devices</li><li>Subnet calculator, notepad, session history</li></ul>
    <a class="btn" href="index.html#download">Download</a>
  </div>
  <div class="plan best">
    {LAUNCH_BADGE}
    <h3>Pro monthly</h3><div class="price">{MONTHLY_PRICE}</div>
    {LAUNCH_NOTE}
    <ul><li>Everything in Free</li><li>Config backups, scheduled, with Git history</li><li>Config checks after every backup</li><li>Push config to many devices, safely</li><li>Network map from CDP and LLDP</li><li>Run commands and collect inventory</li><li>Syslog server and backups after a change</li><li>Live device status and alerts</li><li>Every update while subscribed</li><li>Cancel any time; Free keeps working</li></ul>
    {buy(BUY_MONTHLY, 'Start Pro')}
  </div>
  <div class="plan">
    <h3>Pro one time</h3><div class="price">$99 <small>once</small></div>
    <ul><li>Everything in Pro monthly</li><li>Yours to keep, no subscription</li><li>All 5.x updates included</li></ul>
    {buy(BUY_ONCE, 'Buy once', 'btn')}
  </div>
</div>
<p class="notice" id="soon">Rackside Pro goes on sale with version 5.2. Until then every feature is free. Prices are in US dollars; tax is added at checkout where it applies.</p>
""")
pricing += band("""
<div class="grid-head"><span class="caption">Questions</span><h2>About buying</h2></div>
<div class="faq">
LAUNCH_FAQ_HERE
<details><summary>How does the trial work?</summary><p>Every Pro feature is on for 14 days after you first open Rackside 5.2 or later. No card, no account. When it ends, consoles and network tools keep working and your saved backups stay where they are.</p></details>
<details><summary>How many computers can I use?</summary><p>One license is for one person on up to 3 of their own computers. Move it from Settings › Rackside Pro › Move to another computer.</p></details>
<details><summary>Can I get a refund?</summary><p>Yes, within 30 days, no questions asked. See <a href="terms.html">Terms and refunds</a>.</p></details>
<details><summary>Does Pro need the internet?</summary><p>Only to activate. After that the key is re-checked every few days, and Pro keeps working offline for up to 30 days, so labs and flights are fine.</p></details>
<details><summary>Who handles payment?</summary><p>Polar, our reseller, processes payments and sales tax, and emails your receipt and key. We never see your card number.</p></details>
<details><summary>Do you have team or student pricing?</summary><p>Yes. Email us for team licenses, or for a student license if you're studying for a network certification.</p></details>
</div>""".replace('LAUNCH_FAQ_HERE', LAUNCH_FAQ), alt=True)
page('pricing.html', 'Pricing · Rackside', 'Rackside is free for serial, SSH and Telnet consoles. Rackside Pro adds config backups, push config, a network map and more, with a 14-day free trial.', pricing, 'pricing.html')

# ------------------------------------------------------------------ help
helpbody = head('Help', 'Getting started with Rackside', 'Short answers to the things people ask most. Something missing? Use Report a bug in Settings › About, or get in touch below.')
helpbody += band("""
<div class="prose">
<h2 id="install">Installing</h2>
<p>Download the right file for your computer from the <a href="index.html#download">download section</a>, then follow the <a href="index.html#first-launch">first launch steps</a>. You only install once: Rackside updates itself.</p>

<h2 id="console">Your first console connection</h2>
<ol>
<li>Plug the console cable into your computer and the switch.</li>
<li>Open Rackside. On <b>Connect › Serial / USB</b> the cable appears by itself, usually within a second.</li>
<li>Click it. Rackside uses 9600 baud by default, presses Enter for you, and tells you if nothing answers (usually the wrong speed: use <b>Detect baud rate</b> in the terminal's menu).</li>
</ol>
<p>No cable showing? Windows may need the driver for your cable's chip (FTDI, Prolific, Silicon Labs or CH340), and on Linux see below.</p>

<h2 id="linux">Linux: console cables, TFTP and syslog</h2>
<p>To use USB console cables, add yourself to the serial group once, then sign out and back in:</p>
<pre>sudo usermod -aG dialout $USER</pre>
<p>The TFTP and syslog servers use ports 69 and 514. Rackside explains the one-time step it needs the first time you start them.</p>

<h2 id="ssh">SSH and Telnet</h2>
<p>On <b>Connect › Network</b>, type an address (for example <code>admin@10.0.0.1</code>) and press Enter. Save it to Devices to keep the address, sign-in and notes together. The first time you connect, Rackside shows the device's key fingerprint: check it matches before trusting it.</p>

<h2 id="pro">Rackside Pro and your license key</h2>
<ul>
<li><b>Activate:</b> Settings › Rackside Pro, paste the key from your purchase email, click Activate.</li>
<li><b>New computer:</b> on the old one, click <b>Move to another computer</b>, then activate on the new one. Lost the old computer? Email us and we'll free the slot.</li>
<li><b>“That key can’t be used on another computer”</b> means it's active on 3 computers already.</li>
<li><b>Offline:</b> Pro keeps working for up to 30 days without internet.</li>
</ul>

<h2 id="move">Moving to a new computer</h2>
<p>Settings › Devices › <b>Move to another computer › Export</b> saves your devices, sign-in profiles, notes and settings to one file locked with a password you choose. On the new computer, choose <b>Import</b>. Backups live in your Documents folder (or the folder you picked), so copy that too.</p>

<h2 id="updates">Updates</h2>
<p>Rackside checks every few hours, downloads in the background and installs when you quit. <b>Settings › General › Check now</b> does it straight away.</p>

<h2 id="contact">Contact and bug reports</h2>
<p>In the app: <b>Settings › About › Report a bug</b> fills in your version and system for you. Or open an issue on <a href="%s" rel="noopener">GitHub</a>. Issues there are public, so leave out passwords and configs.</p>
</div>""" % ISSUES)
page('help.html', 'Help · Rackside', 'How to install Rackside, connect a console cable, use SSH, activate Rackside Pro and move to a new computer.', helpbody, 'help.html')

# ------------------------------------------------------------------ changelog
notes = json.load(open(os.path.join(HERE, 'release-notes.json'), encoding='utf-8'), object_pairs_hook=OrderedDict)
log = head("What's new", 'Every version of Rackside', 'Rackside updates itself, so you always have the newest version. Here is what changed in each one.')
items = ''
for ver, lines in notes.items():
    items += f'<h2 id="v{html.escape(ver)}">Version {html.escape(ver)}</h2><ul>' + ''.join(
        f'<li>{html.escape(x)}</li>' for x in lines) + '</ul>'
log += band(f'<div class="prose log">{items}</div>')
page('changelog.html', "What's new · Rackside", 'Release notes for every version of Rackside, the console app for network engineers.', log, 'changelog.html')

# ------------------------------------------------------------------ legal pages
def legal(name, src, title, desc):
    text = open(os.path.join(HERE, src), encoding='utf-8').read()
    first, rest = text.split('\n', 1)
    body = head('Legal', html.escape(first.title()), '') + band(f'<div class="prose legal"><pre>{html.escape(rest.strip())}</pre></div>')
    page(name, f'{title} · Rackside', desc, body)

legal('eula.html', 'eula.txt', 'License agreement', 'The Rackside end user license agreement.')
legal('privacy.html', 'privacy.txt', 'Privacy policy', 'What Rackside sends over the internet, and what never leaves your computer.')
legal('terms.html', 'terms.txt', 'Terms of sale and refunds', 'How buying Rackside Pro works, and the 30-day refund policy.')

# ------------------------------------------------------------------ comparisons
def compare(name, other, h1, lead, rows, extra, desc):
    tr = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a, b, c in rows)
    body = head('Compare', h1, lead)
    body += band(f"""<div class="prose" style="max-width:none">
<table class="compare"><thead><tr><th style="width:30%"></th><th>Rackside</th><th>{other}</th></tr></thead><tbody>{tr}</tbody></table>
<p style="margin-top:14px;font-size:13px">Based on each product's public information as of December 2026. Corrections welcome.</p></div>""")
    body += band(f'<div class="prose">{extra}<p style="margin-top:20px"><a class="btn accent" href="index.html#download">Download Rackside free</a></p></div>', alt=True)
    page(name, f'{h1} · Rackside', desc, body)

compare('putty-alternative.html', 'PuTTY', 'A PuTTY alternative built for network gear',
        'PuTTY is a classic. Rackside keeps what people like about it (highlight to copy, right-click to paste) and adds what network engineers end up doing in five other tools.',
        [('Price', 'Free; Pro adds backups, push config and more', 'Free, open source'),
         ('Windows, Mac and Linux', 'Yes, the same app on all three', 'Windows; Unix versions exist, no official Mac app'),
         ('Finds your console cable', 'Yes, automatically', 'You look up the COM port'),
         ('Tabs and split panes', 'Yes', 'One window per session'),
         ('Saved devices with notes and folders', 'Yes', 'Saved sessions'),
         ('Config backups and diff', 'Pro', 'No'),
         ('TFTP and syslog servers built in', 'TFTP free, syslog Pro', 'No'),
         ('Imports your PuTTY sessions', 'Yes', '-')],
        '<h2>Coming from PuTTY</h2><p>Settings › Terminal › <b>Work like PuTTY</b> makes selection and pasting behave the way your hands expect. Settings › Devices › Import brings in your saved PuTTY sessions in one step.</p>',
        'Looking for a PuTTY alternative for Mac, Windows or Linux? Rackside finds your console cable automatically and adds tabs, config backups and network tools.')

compare('securecrt-alternative.html', 'SecureCRT', 'A SecureCRT alternative for network engineers',
        'SecureCRT is a powerful paid terminal. Rackside focuses on switches, routers and firewalls, and puts backups, a network map and push config next to your sessions.',
        [('Price', 'Free for consoles; Pro from $7.99 a month, or $99 once', 'Paid license'),
         ('Windows, Mac and Linux', 'Yes', 'Yes'),
         ('Finds your console cable', 'Yes, automatically', 'You pick the port'),
         ('Config backups with Git history', 'Pro', 'With your own scripts'),
         ('Push a change to many devices, with preview', 'Pro', 'With your own scripts'),
         ('Network map from CDP and LLDP', 'Pro', 'No'),
         ('Imports your SecureCRT sessions', 'Yes', '-')],
        '<h2>Coming from SecureCRT</h2><p>Settings › Devices › Import reads your SecureCRT sessions, folders included. Many day-to-day jobs that need a SecureCRT script, such as backing up configs or pushing the same change to 40 switches, are built into Rackside Pro.</p>',
        'A SecureCRT alternative for network engineers: serial, SSH and Telnet with config backups, push config and a network map built in.')

compare('mac-serial-console.html', 'Terminal and screen', 'A serial console app for Mac',
        'On a Mac, the usual way to reach a switch console is screen in Terminal. Rackside finds the cable for you and keeps every session, log and backup in one window.',
        [('Finds the cable', 'Yes, by name and chip', 'You find /dev/tty.usbserial-… yourself'),
         ('Baud rate', 'Detects it', 'You type it'),
         ('Scrollback, search and logs', 'Yes, every session logged', 'Limited'),
         ('USB-C console ports on newer switches', 'Yes', 'Sometimes'),
         ('XMODEM to recover a switch', 'Built in', 'Needs extra tools')],
        '<h2>Which cables work?</h2><p>USB console cables with FTDI, Prolific, Silicon Labs or CH340 chips, and the USB-C or mini-USB console ports on newer switches. Apple silicon and Intel Macs, macOS 12 or later.</p>',
        'Connect to a switch or router console from a Mac without screen or Terminal: Rackside finds the USB console cable and detects the speed.')

# ------------------------------------------------------------------ press kit
shots = [('dark-connect', 'Connect: console cables appear by themselves'), ('dark-devices', 'Devices'),
         ('dark-backups', 'Config backups'), ('dark-netmap', 'Network map'), ('dark-portmap', 'Port mapper'),
         ('dark-tools', 'Tools'), ('light-session', 'A terminal session'), ('light-connect', 'Connect (light)')]
cards = ''.join(
    f'<a class="card" href="img/{f}.webp" download style="text-decoration:none"><img src="img/{f}.webp" alt="{html.escape(t)}" style="width:100%;border-radius:6px;border:1px solid var(--border)"><p>{html.escape(t)}</p></a>'
    for f, t in shots)
pressbody = head('Press', 'Rackside press kit', 'Everything you need to write about or review Rackside. Want a free Pro license for a review? Get in touch.')
pressbody += band("""<div class="prose">
<h2>In one line</h2><p>Rackside is a console app for network engineers that finds your console cable and keeps config backups, a network map and push config in the same window.</p>
<h2>In one paragraph</h2><p>Rackside is a desktop app for Windows, macOS and Linux that connects to switches, routers and firewalls over USB console cables, USB-C console ports, SSH and Telnet. It detects console cables automatically, and its Pro tier adds scheduled config backups with Git history, config checks, push config across many devices, a network map from CDP and LLDP, a syslog server and live device status. It is made by Brayden Dolph, an independent developer.</p>
<h2>Logo</h2><p><a href="img/icon.svg" download>App icon (SVG)</a> · <a href="img/icon-180.png" download>App icon (PNG)</a> · <a href="img/share.png" download>Social preview image</a></p>
</div>""")
pressbody += band(f'<div class="grid-head"><span class="caption">Screenshots</span><h2>Click to download</h2></div><div class="cards">{cards}</div>', alt=True)
page('press.html', 'Press kit · Rackside', 'Logos, screenshots and a description of Rackside for reviewers and press.', pressbody)

print('built', sorted(f for f in os.listdir(OUT) if f.endswith('.html')))
