from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


OUTPUT = Path(__file__).resolve().parent.parent / "docs" / "Crown_Rush_Project_Report.pdf"
PAGE_WIDTH, PAGE_HEIGHT = letter
NAVY = colors.HexColor("#102334")
NAVY_DARK = colors.HexColor("#0A1723")
INK = colors.HexColor("#243447")
MUTED = colors.HexColor("#607387")
CYAN = colors.HexColor("#17A9C5")
CYAN_PALE = colors.HexColor("#E8F6F8")
GOLD = colors.HexColor("#E5AE36")
GOLD_PALE = colors.HexColor("#FFF6DF")
GREEN = colors.HexColor("#347A62")
LINE = colors.HexColor("#D8E1E8")
PAPER = colors.white

font_dir = Path(r"C:\Windows\Fonts")
regular_font = font_dir / "segoeui.ttf"
bold_font = font_dir / "segoeuib.ttf"
if regular_font.exists() and bold_font.exists():
    pdfmetrics.registerFont(TTFont("ReportSans", str(regular_font)))
    pdfmetrics.registerFont(TTFont("ReportSans-Bold", str(bold_font)))
    pdfmetrics.registerFontFamily(
        "ReportSans",
        normal="ReportSans",
        bold="ReportSans-Bold",
        italic="ReportSans",
        boldItalic="ReportSans-Bold",
    )
    FONT = "ReportSans"
    FONT_BOLD = "ReportSans-Bold"
else:
    FONT = "Helvetica"
    FONT_BOLD = "Helvetica-Bold"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="BodyReport", fontName=FONT, fontSize=9.2, leading=13.1,
    textColor=INK, spaceAfter=6,
))
styles.add(ParagraphStyle(
    name="SmallReport", fontName=FONT, fontSize=7.8, leading=10.3,
    textColor=MUTED, spaceAfter=3,
))
styles.add(ParagraphStyle(
    name="HeadingReport", fontName=FONT_BOLD, fontSize=17, leading=21,
    textColor=NAVY, spaceBefore=1, spaceAfter=7,
))
styles.add(ParagraphStyle(
    name="SubheadReport", fontName=FONT_BOLD, fontSize=10.4, leading=13,
    textColor=CYAN, spaceBefore=7, spaceAfter=4,
))
styles.add(ParagraphStyle(
    name="CoverKicker", fontName=FONT_BOLD, fontSize=9, leading=12,
    textColor=CYAN, spaceAfter=11,
))
styles.add(ParagraphStyle(
    name="CoverTitle", fontName=FONT_BOLD, fontSize=31, leading=36,
    textColor=PAPER, spaceAfter=10,
))
styles.add(ParagraphStyle(
    name="CoverSubtitle", fontName=FONT, fontSize=13, leading=19,
    textColor=colors.HexColor("#D8E7EF"), spaceAfter=12,
))
styles.add(ParagraphStyle(
    name="TableHead", fontName=FONT_BOLD, fontSize=8, leading=10,
    textColor=PAPER,
))
styles.add(ParagraphStyle(
    name="TableBody", fontName=FONT, fontSize=7.7, leading=10.3,
    textColor=INK,
))
styles.add(ParagraphStyle(
    name="TableBodyBold", fontName=FONT_BOLD, fontSize=7.7, leading=10.3,
    textColor=NAVY,
))
styles.add(ParagraphStyle(
    name="CoverMetaLabel", fontName=FONT_BOLD, fontSize=7.3, leading=9,
    textColor=colors.HexColor("#80D8E7"),
))
styles.add(ParagraphStyle(
    name="CoverMetaValue", fontName=FONT_BOLD, fontSize=9, leading=12,
    textColor=PAPER,
))
styles.add(ParagraphStyle(
    name="Callout", fontName=FONT, fontSize=8.5, leading=12,
    textColor=NAVY, spaceAfter=0,
))


def para(text, style="BodyReport"):
    return Paragraph(text, styles[style])


def bullet_list(items):
    return ListFlowable(
        [ListItem(para(item), leftIndent=9) for item in items],
        bulletType="bullet",
        bulletFontName=FONT,
        bulletFontSize=6,
        bulletColor=CYAN,
        leftIndent=17,
        bulletDedent=7,
        spaceAfter=3,
    )


def make_table(rows, widths, header=True, row_bands=True, padding=6):
    table = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), padding),
        ("RIGHTPADDING", (0, 0), (-1, -1), padding),
        ("TOPPADDING", (0, 0), (-1, -1), padding),
        ("BOTTOMPADDING", (0, 0), (-1, -1), padding),
        ("LINEBELOW", (0, 0), (-1, -1), 0.35, LINE),
    ]
    if header:
        commands.extend([
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), PAPER),
            ("LINEBELOW", (0, 0), (-1, 0), 0, NAVY),
        ])
    if row_bands:
        start_row = 1 if header else 0
        for row_index in range(start_row, len(rows)):
            if (row_index - start_row) % 2 == 1:
                commands.append(("BACKGROUND", (0, row_index), (-1, row_index), colors.HexColor("#F4F7F9")))
    table.setStyle(TableStyle(commands))
    return table


def draw_page(canvas, doc):
    canvas.saveState()
    if doc.page == 1:
        canvas.setFillColor(NAVY_DARK)
        canvas.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=1, stroke=0)
        canvas.setFillColor(NAVY)
        canvas.rect(0, PAGE_HEIGHT - 0.18 * inch, PAGE_WIDTH, 0.18 * inch, fill=1, stroke=0)
        canvas.setFillColor(CYAN)
        canvas.rect(0.62 * inch, PAGE_HEIGHT - 0.22 * inch, 1.15 * inch, 0.035 * inch, fill=1, stroke=0)
        canvas.setStrokeColor(colors.HexColor("#234357"))
        canvas.setLineWidth(0.7)
        canvas.line(0.62 * inch, 0.73 * inch, PAGE_WIDTH - 0.62 * inch, 0.73 * inch)
        canvas.setFillColor(colors.HexColor("#B3C5D0"))
        canvas.setFont(FONT, 7.5)
        canvas.drawString(0.62 * inch, 0.48 * inch, "ITSD 85  |  MOBILE GAME DEVELOPMENT")
        canvas.drawRightString(PAGE_WIDTH - 0.62 * inch, 0.48 * inch, "PROJECT DOSSIER  /  2026")
    else:
        canvas.setFillColor(NAVY)
        canvas.setFont(FONT_BOLD, 7.5)
        canvas.drawString(0.62 * inch, PAGE_HEIGHT - 0.42 * inch, "CROWN RUSH: ARENA SHOWDOWN")
        canvas.setFillColor(MUTED)
        canvas.setFont(FONT, 7.3)
        canvas.drawRightString(PAGE_WIDTH - 0.62 * inch, PAGE_HEIGHT - 0.42 * inch, "PROJECT AND TECHNICAL REPORT")
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.55)
        canvas.line(0.62 * inch, PAGE_HEIGHT - 0.51 * inch, PAGE_WIDTH - 0.62 * inch, PAGE_HEIGHT - 0.51 * inch)
        canvas.line(0.62 * inch, 0.57 * inch, PAGE_WIDTH - 0.62 * inch, 0.57 * inch)
        canvas.setFillColor(MUTED)
        canvas.setFont(FONT, 7.2)
        canvas.drawString(0.62 * inch, 0.38 * inch, "ITSD 85  |  RELEASE 1.4.2")
        canvas.drawRightString(PAGE_WIDTH - 0.62 * inch, 0.38 * inch, f"PAGE {doc.page}")
    canvas.restoreState()


def section_title(number, title):
    return KeepTogether([
        para(f"{number}  /  {title.upper()}", "HeadingReport"),
        HRFlowable(width="100%", thickness=1.2, color=GOLD, spaceBefore=0, spaceAfter=10),
    ])


def build_report():
    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=letter,
        rightMargin=0.62 * inch,
        leftMargin=0.62 * inch,
        topMargin=0.72 * inch,
        bottomMargin=0.78 * inch,
        title="Crown Rush: Arena Showdown - Project and Technical Report",
        author="Crown Rush Development Team",
        subject="ITSD 85 mobile game project overview, implementation, and release",
    )
    content_width = PAGE_WIDTH - doc.leftMargin - doc.rightMargin
    story = []

    story.extend([
        Spacer(1, 1.42 * inch),
        para("PROJECT REPORT  /  FINAL LABORATORY PROJECT", "CoverKicker"),
        para("CROWN RUSH:<br/>ARENA SHOWDOWN", "CoverTitle"),
        para("A mobile-first arcade vehicle combat game with a five-level campaign, standalone Endless survival, and local Wi-Fi play.", "CoverSubtitle"),
        HRFlowable(width="100%", thickness=2, color=GOLD, spaceBefore=5, spaceAfter=20),
    ])
    cover_rows = [
        [para("COURSE", "CoverMetaLabel"), para("ENGINE", "CoverMetaLabel"), para("PLATFORM", "CoverMetaLabel")],
        [para("ITSD 85", "CoverMetaValue"), para("Godot 4.7 / GDScript", "CoverMetaValue"), para("Android and desktop testing", "CoverMetaValue")],
        [para("GENRE", "CoverMetaLabel"), para("MODES", "CoverMetaLabel"), para("RELEASE", "CoverMetaLabel")],
        [para("2D top-down vehicle combat", "CoverMetaValue"), para("Campaign + Endless + 2-4 player LAN", "CoverMetaValue"), para("Version 1.4.2  |  Code 9", "CoverMetaValue")],
    ]
    cover_table = Table(cover_rows, colWidths=[content_width / 3.0] * 3, hAlign="LEFT")
    cover_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#142B3B")),
        ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#315267")),
        ("INNERGRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#315267")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.extend([
        cover_table,
        Spacer(1, 0.35 * inch),
        para("Prepared from the project design document, README, credits, Godot settings, and implemented gameplay/network scripts.", "CoverSubtitle"),
        PageBreak(),
    ])

    story.extend([
        section_title("01", "Background and purpose"),
        para("<b>Crown Rush: Arena Showdown</b> is an academic final laboratory project for ITSD 85 - Mobile Game Development with Level Progression and Offline/Online Multiplayer. It applies the course brief to a self-contained, arcade-style driving game designed first for landscape mobile play."),
        para("The project combines a short-session campaign, a standalone Endless survival run, and a local-network competition mode. Its central design goal is to make movement, collection, combat, and progression immediately readable on a phone while keeping solo play available without a network connection."),
        para("Project objectives", "SubheadReport"),
        bullet_list([
            "Demonstrate responsive top-down vehicle handling, combat, pickups, and distinct arena hazards.",
            "Provide five sequential campaign levels with crown and car-destruction goals, difficulty progression, results, and persistent unlocks.",
            "Offer a separate, timer-free Endless run with escalating player-targeting AI and independent persistent crown and car-destruction records.",
            "Support 2-4 player matches over one Wi-Fi network with host-and-join flow and host-controlled start.",
            "Deliver mobile controls, desktop test controls, audio settings, and a complete menu-to-result loop.",
        ]),
        para("Project identity", "SubheadReport"),
        para("The title screen displays the credit, 'Created by Rod Andro Cutillar.' The project and course context are documented in the GDD, README, and credits."),
        para("Release snapshot", "SubheadReport"),
    ])
    snapshot_rows = [
        [para("ITEM", "TableHead"), para("PROJECT CONFIGURATION", "TableHead")],
        [para("Engine and code", "TableBodyBold"), para("Godot Engine 4.7 project; GDScript; current export performed with Godot 4.7.2 stable.", "TableBody")],
        [para("Rendering and layout", "TableBodyBold"), para("2D Compatibility Renderer; 1280 x 720 logical viewport; canvas-items stretch; landscape orientation.", "TableBody")],
        [para("Android target", "TableBodyBold"), para("Package org.itsd85.crownrush; API 24 minimum and API 36 target; ARM64, ARMv7, and x86_64 export architectures.", "TableBody")],
        [para("Networking", "TableBodyBold"), para("ENet listen-server, maximum four total peers, UDP port 7777; host displays local IPv4 addresses and guests enter one manually.", "TableBody")],
        [para("Android build", "TableBodyBold"), para("Version 1.4.2 / code 9 debug APK exported with Godot 4.7.2 stable; release keystore not configured.", "TableBody")],
    ]
    story.extend([make_table(snapshot_rows, [1.35 * inch, content_width - 1.35 * inch]), PageBreak()])

    story.extend([
        section_title("02", "Gameplay and content"),
        para("Players steer and drift to collect crowns, engage rivals with a roof-mounted cannon, and take temporary power-ups from mystery boxes. Campaign levels require both a crown target and a player-attributed car-destruction target before time expires; vehicle destruction or timeout causes a loss. Endless has no campaign goal or countdown: it tracks crowns and player-attributed car destroys, saves separate best totals, and ends when the player's vehicle is destroyed. Local Wi-Fi play compares all players' crown totals when its timer expires."),
        para("Game modes", "SubheadReport"),
    ])
    mode_rows = [
        [para("MODE", "TableHead"), para("PLAY", "TableHead"), para("PROGRESSION AND RESULT", "TableHead")],
        [para("Campaign", "TableBodyBold"), para("One player versus AI rivals. Each of five arenas has crown and car-destruction goals; pursuit range scales with level aggression.", "TableBody"), para("Winning unlocks the next level. Results award up to three stars and save level scores/settings locally.", "TableBody")],
        [para("Endless", "TableBodyBold"), para("Standalone survival arena with no timer or campaign goal. Collect crowns, destroy rivals, and face an additional increasingly aggressive rival every 45 seconds up to four.", "TableBody"), para("Ends on vehicle destruction. Saves separate best crown and car-destruction totals without changing campaign progress.", "TableBody")],
        [para("Local Wi-Fi", "TableBodyBold"), para("Two to four phones or PCs on the same local network. One hosts; up to three guests join using the host's address.", "TableBody"), para("The host starts once at least one guest is ready. A 90-second match synchronizes cars and crowns and shows all player standings.", "TableBody")],
    ]
    story.extend([make_table(mode_rows, [1.05 * inch, 2.55 * inch, content_width - 3.60 * inch]), para("Campaign progression", "SubheadReport")])
    level_rows = [
        [para("LEVEL", "TableHead"), para("ARENA", "TableHead"), para("CROWNS / CARS / TIME", "TableHead"), para("RIVALS", "TableHead"), para("FEATURE", "TableHead")],
        [para("1", "TableBodyBold"), para("Training Arena", "TableBody"), para("5 / 1 / 90 s", "TableBody"), para("1", "TableBody"), para("Open asphalt; introductory AI.", "TableBody")],
        [para("2", "TableBodyBold"), para("Desert Clash", "TableBody"), para("7 / 1 / 85 s", "TableBody"), para("2", "TableBody"), para("Sand and rock obstacles.", "TableBody")],
        [para("3", "TableBodyBold"), para("Neon Streets", "TableBody"), para("8 / 2 / 80 s", "TableBody"), para("3", "TableBody"), para("Street grid and moving laser.", "TableBody")],
        [para("4", "TableBodyBold"), para("Junkyard Battle", "TableBody"), para("10 / 2 / 75 s", "TableBody"), para("3", "TableBody"), para("Scrap maze and aggressive AI.", "TableBody")],
        [para("5", "TableBodyBold"), para("Champion Arena", "TableBody"), para("12 / 3 / 70 s", "TableBody"), para("4", "TableBody"), para("Elite rivals and rotating laser.", "TableBody")],
    ]
    story.extend([
        make_table(level_rows, [0.48 * inch, 1.30 * inch, 1.10 * inch, 0.55 * inch, content_width - 3.43 * inch], padding=4),
        para("Controls", "SubheadReport"),
        para("On Android, the 220x220 left virtual joystick steers and accelerates or reverses; 112x112 FIRE and BOOST touch areas sit at the lower right, with a 56x56 PAUSE control at the upper right. Desktop testing uses WASD or arrow keys, Space to fire, Shift to boost, and Escape to pause."),
        PageBreak(),
    ])

    story.extend([
        section_title("03", "Game systems and architecture"),
        para("Vehicle handling", "SubheadReport"),
        para("Vehicles are CharacterBody2D nodes driven by a shared controller. The controller separates forward and lateral velocity, applies acceleration, braking, reverse, friction, speed-scaled steering, and lateral drift grip, then resolves collisions through Godot physics. Project-wide 2D physics interpolation smooths rendered movement between physics ticks. Driver names stay attached to their cars and counter-rotate to remain level, avoiding independent label jitter."),
        para("Combat and pickups", "SubheadReport"),
        para("Vehicles have 100 base health and a roof cannon with a 0.42-second base cooldown. Projectiles travel at high speed and deal 25 damage. Destruction triggers an explosion and crown drops. Mystery boxes grant an eight-second Nitro, Shield, or Rapid Fire effect; boost fuel also supports a manual speed surge."),
        para("Enemy targeting", "SubheadReport"),
        para("AI rivals consistently target the living player inside an aggression-scaled engagement radius instead of re-rolling their target every physics frame. Campaign aggression rises with the selected level, expanding pursuit range with difficulty. Endless rivals receive aggression from elapsed-run time, so later waves pursue from farther away. Outside engagement range, rivals hunt crowns or wander."),
        para("Crowns and progression", "SubheadReport"),
        para("Crowns increase score and visible vehicle scale, up to 1.45x. Campaign wins require both the level's crown goal and player-attributed car-destruction goal before time expires; losing occurs when health reaches zero or time expires before both are met. Star ratings use remaining time: three stars at 50 percent or more, two at 25 percent or more, and one for any other successful clear."),
        para("Campaign progress and audio preferences are stored with Godot ConfigFile at user://save.cfg. The saved data includes unlocked levels, per-level stars and high scores, music/SFX preferences, volume, and touch-control opacity. Endless uses independent endless.high_score and endless.high_cars_destroyed keys; updating campaign progress does not change either record."),
        para("Endless scoring and difficulty", "SubheadReport"),
        para("The live HUD shows current car destroys and both best records. The result screen reports crowns and cars destroyed this run, survival time, and the separate best-crown and best-car totals. Only player-attributed enemy destroys count. One AI rival starts the run; additional rivals arrive every 45 seconds until four are active, with aggression and speed increasing over time."),
        para("Local multiplayer", "SubheadReport"),
        para("The host creates an ENet server on UDP port 7777 and accepts up to three guests. Guests connect using the host's displayed IPv4 address. The host starts the match when the group has 2-4 players. The game synchronizes each car's position, rotation, velocity, health, and crown count. Client fire requests are validated and projectiles are spawned by the host for all peers; hit damage is host-authoritative, with health and elimination state broadcast to every peer. Each peer simulates only its owned car. If a player leaves, the remaining roster and scoreboard update; if fewer than two players remain, the session returns to the lobby."),
        para("The Android export declares INTERNET for socket access, plus network/Wi-Fi state and Wi-Fi multicast permissions. These are install-time manifest permissions; no runtime network permission prompt is used for the API 36 target."),
        para("Scene and service structure", "SubheadReport"),
    ])
    architecture_rows = [
        [para("LAYER", "TableHead"), para("RESPONSIBILITY", "TableHead")],
        [para("Scenes", "TableBodyBold"), para("Title/menu/mode/level/lobby/result/settings screens; player/enemy vehicles, crowns, projectiles, crates, effects, and campaign/Endless/online arenas.", "TableBody")],
        [para("Autoloads", "TableBodyBold"), para("GameState manages progression/settings; Net manages ENet peers; AudioManager synthesizes and plays audio; SceneTransitions coordinates screen changes; ButtonEffects and EffectPool provide shared UI/effect services.", "TableBody")],
        [para("Gameplay scripts", "TableBodyBold"), para("VehicleController, PlayerCar, EnemyAI, LevelManager, OnlineArena, HUD, ResultManager, MysteryBox, Projectile, and HazardLaser coordinate input and match systems.", "TableBody")],
    ]
    story.extend([make_table(architecture_rows, [1.18 * inch, content_width - 1.18 * inch]), PageBreak()])

    story.extend([
        section_title("04", "Production, tools, and project assets"),
        para("The project is organized as a Godot scene-based application. Reusable actors, controls, effects, levels, and UI screens are separate scenes, with GDScript controllers coordinating behavior. This keeps campaign and online arenas on shared vehicle and HUD systems while allowing each level to define its own layout and hazards."),
        para("Visual production", "SubheadReport"),
        para("Project credits describe original SVG vector artwork for vehicles, arena tiles, obstacles, hazards, crowns, mystery boxes, projectiles, and interface icons. SVG assets are used for crisp scaling across phone resolutions. The official application icon is a centered 512x512 transparent PNG rasterized from assets/art/player_car.svg; its 16:9 car artwork retains its proportions and natural spacing. Endless Mode uses the existing crown icon on the main menu."),
        para("Audio production", "SubheadReport"),
        para("AudioManager generates mono 16-bit PCM AudioStreamWAV content in memory at 22,050 Hz. Code synthesizes UI clicks, cannon shots, collections, power-up sweeps, boost, impacts, explosions, victory/defeat cues, and a looping four-measure chiptune at about 130 BPM. This avoids bundled third-party audio files."),
        para("Tools and platform", "SubheadReport"),
        bullet_list([
            "Godot Engine 4.7 project and GDScript; Android export built with Godot 4.7.2 stable.",
            "Android SDK / Build Tools API 36 and OpenJDK 17 for package inspection and signing.",
            "Compatibility Renderer, 2D scene system, Godot physics, input actions, ConfigFile, and high-level ENet multiplayer.",
            "Project assets are primarily SVG; no separate audio package is required for the synthesized soundtrack and effects.",
        ]),
        para("Result flow", "SubheadReport"),
        para("Campaign results show success or failure, crowns and cars destroyed, remaining time, and star rating; the player may retry, advance to the next unlocked level, or return to the menu. Endless results show crowns and cars destroyed this run, survival time, both Endless best records, and a run-again action. As each summary appears, a win plays the victory SFX and a loss plays the defeat SFX; draws play neither. Online results show victory, defeat, or draw plus all player standings, and allow a return to the lobby. Endless and online play do not advance campaign progress."),
        para("Local Wi-Fi session flow", "SubheadReport"),
    ])
    flow_rows = [
        [para("HOST", "TableHead"), para("CONNECT", "TableHead"), para("START", "TableHead"), para("FINISH", "TableHead")],
        [para("Choose Host Match. The app opens UDP port 7777 and displays available local IPv4 addresses.", "TableBody"), para("On the same Wi-Fi, enter the host's reachable IPv4 address on each guest device. Up to three guests can join.", "TableBody"), para("The host waits for 2-4 connected players, then taps Start Match. Each device controls its own car.", "TableBody"), para("At 90 seconds, all scores are ranked. A tie for first is a draw; with fewer than two peers, return to the lobby.", "TableBody")],
    ]
    story.extend([make_table(flow_rows, [content_width / 4.0] * 4), PageBreak()])

    story.extend([
        section_title("05", "Release, outcomes, and verification"),
        para("Project outcome", "SubheadReport"),
        para("The delivered project brings the course requirements together in one mobile-first game: five campaign arenas, a separate Endless survival mode, independent Endless high score persistence, a result and star system, enlarged touch controls, keyboard controls, custom vector presentation, procedural audio, and local Wi-Fi multiplayer for 2-4 players. Campaign and Endless modes remain playable offline; network access is needed only for LAN play."),
        para("APK release", "SubheadReport"),
        para("The Android package is org.itsd85.crownrush, release 1.4.2 (version code 9), with minimum API 24 and target API 36. It is exported for ARM64, ARMv7, and x86_64. The current APK is debug-signed for testing/sideloading; a configured release keystore is required for a production release."),
        para("Verification performed", "SubheadReport"),
    ])
    verification_rows = [
        [para("CHECK", "TableHead"), para("RESULT", "TableHead")],
        [para("Godot Android export", "TableBodyBold"), para("Version 1.4.2/code 9 debug APK exported successfully with Godot 4.7.2 stable using the Android preset.", "TableBody")],
        [para("Package metadata", "TableBodyBold"), para("Package ID and version 1.4.2/code 9 inspected from the exported APK; API target and configured architectures match the preset.", "TableBody")],
        [para("Network manifest", "TableBodyBold"), para("INTERNET, ACCESS_NETWORK_STATE, ACCESS_WIFI_STATE, and CHANGE_WIFI_MULTICAST_STATE declared in the APK.", "TableBody")],
        [para("APK signature", "TableBodyBold"), para("Android apksigner verified the APK with v2 and v3 signatures. No release keystore is configured.", "TableBody")],
        [para("Project startup", "TableBodyBold"), para("Godot 4.7.2 headless editor import completed. A 60-frame boot smoke test completed with two ObjectDB instances reported leaked at shutdown.", "TableBody")],
        [para("Phone-to-phone play", "TableBodyBold"), para("Not verified here: ADB reported no connected Android devices. Live gameplay, campaign AI pursuit, Endless AI pursuit, and 2-4 player joining need real-device validation.", "TableBody")],
    ]
    story.extend([
        make_table(verification_rows, [1.45 * inch, content_width - 1.45 * inch]),
        para("Install and play", "SubheadReport"),
        bullet_list([
            "Install build/CrownRush.apk on Android test devices. This is a debug-signed build; installation and gameplay have not yet been verified on a physical phone.",
            "Connect every phone to the same non-isolated Wi-Fi network. One player hosts; up to three guests enter the host IPv4 address and join. The host starts the match when everyone is ready.",
            "If they cannot connect, check that the router does not isolate wireless clients and that both devices are on the same local network. The mode currently requires manual host-IP entry and does not provide Internet matchmaking or automatic service discovery.",
        ]),
        Spacer(1, 6),
        Table([[para("SOURCE BASIS  |  README.md; docs/GDD.md; docs/CREDITS.md; docs/CHANGELOG.md; project.godot; export_presets.cfg; GameState.gd; MainMenu.gd; LevelManager.gd; HUD.gd; PlayerCar.gd; ResultManager.gd; AudioManager.gd.", "SmallReport")]], colWidths=[content_width], style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), CYAN_PALE),
            ("BOX", (0, 0), (-1, -1), 0.6, colors.HexColor("#B7DFE5")),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ])),
        Spacer(1, 8),
        para("Report prepared 10 November 2026. Runtime and network behavior can vary with Android device policy, Wi-Fi router settings, and firewall/client-isolation configuration.", "SmallReport"),
    ])

    doc.build(story, onFirstPage=draw_page, onLaterPages=draw_page)
    print(f"Created {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    build_report()
