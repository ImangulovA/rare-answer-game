"""Generate content/it/days/day23.json and content/it/en/day23_en.txt (IT Edition day 23 = 2027-01-23).

Usage (from the project folder):
    python scripts/it/gen_it_day23.py content/it/days/day23.json content/it/en/day23_en.txt
    python scripts/add_en.py content/it/days/day23.json content/it/en/day23_en.txt
    python scripts/it/verify_it_day.py content/it/days/day23.json

Prompts: content/it/candidates_days7-30.json, ids i23r1..i23r7 (r8x spares skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i23r1 file system ----------------
# Golden: en.wikipedia.org/wiki/ReiserFS (read 2026-12-31): "it was the first journaling file system to be included in
# the standard kernel." and "Namesys went out of business in 2008 after Reiser's conviction for murder."
GOLDEN_R1 = ("ReiserFS", "первая журналируемая файловая система в стандартном ядре Linux; компания Namesys закрылась в 2008 году после того, как её основателя Ханса Райзера осудили за убийство",
             "the first journaling file system in the standard Linux kernel; its company Namesys went out of business in 2008 after founder Hans Reiser was convicted of murder")
R1 = """
NTFS | энтфс, нтфс, ntfs windows | 0.25 | NTFS | ntfs windows
ext4 | ext 4, экст4, экст 4, extfs4, ext4fs | 0.17 | ext4 | ext 4, extfs4
FAT32 | fat 32, фат32, фат 32, fat | 0.12 | FAT32 | fat 32, fat
exFAT | эксфат, экс фат, ex fat, exfat32 | 0.06 | exFAT | ex fat
APFS | апфс, apple file system, apple fs | 0.045 | APFS | apple file system
HFS Plus | hfs plus, mac os extended, mac os journaled, хфс плюс | 0.025 | HFS Plus | mac os extended, mac os journaled
Btrfs | бтрфс, баттер фс, butter fs, бутер фс, btr fs, butterfs | 0.03 | Btrfs | butterfs, butter fs, btr fs
ZFS | зфс, зэт эф эс | 0.04 | ZFS | zettabyte file system
XFS | хфс xfs, икс эф эс, xfs linux | 0.02 | XFS | xfs linux
ext3 | ext 3, экст3, экст 3 | 0.025 | ext3 | ext 3
ext2 | ext 2, экст2, экст 2 | 0.025 | ext2 | ext 2
FAT16 | fat 16, фат16, фат 16 | 0.02 | FAT16 | fat 16
FAT12 | fat 12, фат12, фат 12 | 0.008 | FAT12 | fat 12
ReFS | рефс, resilient file system | 0.008 | ReFS | resilient file system
UFS | юфс, unix file system, ufs2, ufs1 | 0.01 | UFS | unix file system, ufs2
JFS | джефес, jfs ibm, journaled file system | 0.006 | JFS | journaled file system
ReiserFS | рейзерфс, рейзер фс, reiser fs, reiser4, reiserfs 3 | 0.002 | ReiserFS | reiser fs, reiser4
F2FS | ф2фс, f2 fs, flash friendly file system | 0.006 | F2FS | flash friendly file system, f2 fs
HPFS | хпфс, high performance file system | 0.004 | HPFS | high performance file system
ISO 9660 | iso9660, iso, cdfs, исо 9660 | 0.006 | ISO 9660 | iso9660, cdfs
UDF | юдф, universal disk format | 0.006 | UDF | universal disk format
CIFS | сифс | 0.003 | CIFS | common internet file system
SMB | смб, samba, самба, smb2, smb3 | 0.015 | SMB | samba, smb2, smb3
NFS | нфс, network file system, nfs4 | 0.025 | NFS | network file system, nfs4
AFS | афс, andrew file system | 0.002 | AFS | andrew file system
HDFS | хдфс, hadoop distributed file system, hadoop fs | 0.012 | HDFS | hadoop distributed file system, hadoop file system
GFS | гфс, google file system | 0.004 | GFS | google file system
Ceph | цеф, сэф, cephfs, цеффс | 0.008 | Ceph | cephfs
GlusterFS | глюстерфс, глюстер, gluster | 0.006 | GlusterFS | gluster
Lustre | ластр, лустр, lustre fs | 0.003 | Lustre | lustre fs
OCFS2 | ocfs, oracle cluster file system | 0.001 | OCFS2 | ocfs, oracle cluster file system
GFS2 | гфс2, global file system 2 | 0.0012 | GFS2 | global file system 2
SquashFS | сквош фс, squash fs, сквашфс, squashfs | 0.008 | SquashFS | squash fs
OverlayFS | оверлей фс, overlay fs, overlayfs, overlay2 | 0.006 | OverlayFS | overlay fs, overlay2
tmpfs | тмпфс, tmp fs, temp fs | 0.012 | tmpfs | tmp fs
procfs | проц фс, /proc, proc, procfs linux | 0.008 | procfs | proc, /proc
sysfs | сисфс, sys fs, /sys | 0.004 | sysfs | sys fs, /sys
devtmpfs | девтмпфс, devfs | 0.001 | devtmpfs | devfs
FUSE | фьюз, fuse fs, filesystem in userspace | 0.008 | FUSE | filesystem in userspace, fuse fs
NTFS-3G | ntfs 3g, нтфс 3g, ntfs3g | 0.004 | NTFS-3G | ntfs 3g, ntfs3g
EncFS | энкфс, enc fs | 0.0008 | EncFS | enc fs
eCryptfs | экриптфс, ecrypt fs | 0.001 | eCryptfs | ecrypt fs
LUKS | люкс, лукс, dm-crypt | 0.004 | LUKS | dm-crypt, dm crypt
VFAT | вфат, v fat, vfat32 | 0.004 | VFAT | v fat
UMSDOS | умсдос | 0.0006 | UMSDOS |
Minix | минукс, minix fs, minix file system, minixfs | 0.004 | Minix FS | minix, minixfs
ext | ext1, экст, extended file system | 0.002 | ext | ext1, extended file system
VxFS | вхфс, veritas file system | 0.0012 | VxFS | veritas file system
NSS | novell storage services, нсс | 0.0008 | NSS | novell storage services
NetWare File System | netware, новелл нетвар, nws | 0.0008 | NetWare File System | netware
ADFS | адфс, advanced disc filing system | 0.0008 | ADFS | advanced disc filing system
Files-11 | files11, fiels 11, ods-5, ods5, ods 5 | 0.0008 | Files-11 | files11, ods-5, ods5
BeFS | бефс, be file system, be fs | 0.0015 | BeFS | be file system, be fs
AFFS | аффс, amiga fast file system, ffs amiga, fast file system | 0.0012 | AFFS | amiga fast file system, ffs
OFS | офс, amiga old file system | 0.0006 | OFS | amiga old file system
ProDOS | продос, pro dos | 0.001 | ProDOS | pro dos
DOS 3.3 | dos33, dos 3.3 apple, дос 3.3 | 0.0006 | Apple DOS 3.3 | dos 3.3
CP/M | cpm, cp m, цпм, сп м | 0.002 | CP/M file system | cpm, cp m
Fossil | фоссил, fossil plan 9, venti | 0.0006 | Fossil | fossil plan 9
9P | 9p, plan 9, 9p protocol, план 9 | 0.0015 | 9P | plan 9, 9p protocol
WAFL | вафл, write anywhere file layout | 0.0012 | WAFL | write anywhere file layout
bcachefs | бкэшфс, bcache fs, бикэшфс | 0.002 | bcachefs | bcache fs
NILFS2 | nilfs, нилфс | 0.0006 | NILFS2 | nilfs
JFFS2 | jffs, джффс, jffs2 flash | 0.0015 | JFFS2 | jffs
UBIFS | убифс, ubi fs | 0.0008 | UBIFS | ubi fs
YAFFS | яффс, yaffs2, yet another flash file system | 0.0008 | YAFFS | yaffs2, yet another flash file system
exFAT-FS | | | |
CramFS | крамфс, cram fs | 0.0008 | CramFS | cram fs
ROMFS | ромфс, rom fs | 0.0006 | ROMFS | rom fs
EROFS | еромфс, erofs android | 0.0006 | EROFS | erofs android
ISO 13346 | iso13346, ecma 167 | 0.0006 | ISO 13346 | iso13346, ecma 167
HFS | хфс mac, hierarchical file system | 0.004 | HFS | hierarchical file system
MFS | мфс, macintosh file system, mac fs | 0.0008 | MFS | macintosh file system
VMFS | вмфс, vmware file system, vsphere vmfs | 0.003 | VMFS | vmware file system
Google Drive File Stream | | | |
GPFS | гпфс, ibm spectrum scale, spectrum scale | 0.0008 | GPFS | ibm spectrum scale, spectrum scale
Veritas CFS | | | |
OrangeFS | оранжфс, pvfs, pvfs2 | 0.0006 | OrangeFS | pvfs, pvfs2
SSHFS | сшфс, ssh fs, sshfs fuse | 0.004 | SSHFS | ssh fs
WebDAV | вебдав, web dav, webdav fs | 0.006 | WebDAV | web dav
"""
R1 = "\n".join(l for l in R1.splitlines() if l.strip() and not l.rstrip().endswith("| | | |"))
ROWS1 = [
    ("linux", "это операционная система, а не файловая система", "an operating system, not a file system"),
    ("windows", "это операционная система, а не файловая система", "an operating system, not a file system"),
    ("ssd", "это тип накопителя, а не файловая система", "a type of drive, not a file system"),
    ("raid", "это способ объединения дисков, а не файловая система", "a way of combining disks, not a file system"),
    ("lvm", "это менеджер томов, а не файловая система", "a volume manager, not a file system"),
    ("ftp", "это протокол передачи файлов, а не файловая система", "a file transfer protocol, not a file system"),
    ("mbr", "это схема разметки диска, а не файловая система", "a partition scheme, not a file system"),
    ("gpt", "это схема разметки диска, а не файловая система", "a partition scheme, not a file system"),
    ("файловая система", "нужно назвать конкретную файловую систему", "file system", "name a specific file system"),
]

# ---------------- i23r2 GPU ----------------
# Golden: en.wikipedia.org/wiki/S3_ViRGE (read 2026-12-31): "The S3 ViRGE ... was one of the first 2D/3D accelerators
# designed for the mass market. Introduced in 1996"; "the resulting 3D functionality was both limited and slow" and
# "rendering throughput dropped to the speed of software-based rendering on an entry-level CPU."
GOLDEN_R2 = ("S3 ViRGE", "одна из первых массовых 2D/3D-видеокарт, представленная в 1996 году; её 3D-возможности оказались ограниченными и медленными, а скорость в ряде операций падала до уровня программной отрисовки на процессоре начального уровня",
             "one of the first mass-market 2D/3D accelerators, introduced in 1996; its 3D functionality was limited and slow, and with extra rendering operations its speed dropped to that of software rendering on an entry-level CPU")
R2 = """
GeForce | джифорс, джи форс, nvidia geforce, geforce rtx, geforce gtx, нвидиа геформс | 0.28 | GeForce | nvidia geforce, geforce rtx, geforce gtx
RTX 3060 | rtx3060, 3060, ртх 3060, рт икс 3060, rtx 3060 ti | 0.07 | RTX 3060 | rtx3060, 3060
RTX 4090 | rtx4090, 4090, ртх 4090 | 0.05 | RTX 4090 | rtx4090, 4090
RTX 3080 | rtx3080, 3080, ртх 3080 | 0.03 | RTX 3080 | rtx3080, 3080
GTX 1080 | gtx1080, 1080, гтх 1080, gtx 1080 ti, 1080 ti | 0.045 | GTX 1080 | gtx1080, 1080
GTX 1060 | gtx1060, 1060, гтх 1060 | 0.04 | GTX 1060 | gtx1060, 1060
Radeon | радеон, amd radeon, радеон rx, radeon rx, ati radeon | 0.12 | Radeon | amd radeon, radeon rx, ati radeon
RX 580 | rx580, 580, рх 580, rx 570 | 0.02 | RX 580 | rx580, 580
RX 6800 | rx6800, 6800 xt, rx 6800 xt, рх 6800 | 0.008 | RX 6800 | rx6800, 6800 xt
Quadro | квадро, nvidia quadro | 0.025 | Quadro | nvidia quadro
Tesla | тесла gpu, nvidia tesla, tesla v100, tesla k80, tesla t4 | 0.012 | Nvidia Tesla | tesla, tesla gpu, tesla v100
A100 | а100, nvidia a100, a 100 | 0.02 | A100 | nvidia a100
H100 | н100, nvidia h100, h 100 | 0.025 | H100 | nvidia h100
H200 | н200, nvidia h200 | 0.004 | H200 | nvidia h200
B200 | b200, nvidia b200, blackwell, блэквелл | 0.012 | B200 | nvidia b200, blackwell
V100 | в100, nvidia v100 | 0.008 | V100 | nvidia v100
Titan | титан, nvidia titan, titan x, titan rtx, titan v | 0.012 | Titan | nvidia titan, titan x
Intel Arc | arc, интел арк, arc a770, arc b580, арк | 0.025 | Intel Arc | arc, arc a770, arc b580
Intel UHD Graphics | uhd graphics, uhd, интел uhd, intel uhd | 0.015 | Intel UHD Graphics | uhd graphics, intel uhd
Intel Iris Xe | iris xe, ирис xe, iris, intel iris | 0.015 | Intel Iris Xe | iris xe, intel iris
Intel HD Graphics | hd graphics, intel hd, интел hd, hd 4000 | 0.02 | Intel HD Graphics | hd graphics, intel hd
Apple M1 | m1, м1, apple silicon gpu, m2, m3, m4 | 0.012 | Apple M1 GPU | m1, apple silicon, m2, m3, m4
Mali | мали, arm mali, mali gpu | 0.008 | Mali | arm mali, mali gpu
Adreno | адрено, qualcomm adreno, adreno gpu | 0.008 | Adreno | qualcomm adreno
PowerVR | пауэрвр, power vr, powervr gpu | 0.004 | PowerVR | power vr
Voodoo | 3dfx voodoo, вуду, 3dfx, вуду 3dfx, voodoo2, voodoo 2, voodoo graphics | 0.02 | 3dfx Voodoo | voodoo, 3dfx, voodoo2, voodoo graphics
Riva TNT | tnt, riva tnt2, tnt2, тнт, riva | 0.008 | Riva TNT | tnt, tnt2
GeForce 256 | geforce256, джифорс 256, 256 | 0.01 | GeForce 256 | geforce256
Radeon 9700 | 9700 pro, radeon 9700 pro, радеон 9700, 9700 | 0.004 | Radeon 9700 | 9700 pro, radeon 9700 pro
ATI Rage | rage, рейдж, ati rage pro, rage pro | 0.006 | ATI Rage | rage, rage pro
Matrox | матрокс, matrox millennium, millennium, matrox g400, matrox parhelia, parhelia | 0.006 | Matrox Millennium | matrox, millennium, parhelia
S3 Trio | trio, трио s3, trio64, s3 trio64 | 0.003 | S3 Trio | trio, trio64
S3 ViRGE | virge, вирж, s3 virge | 0.002 | S3 ViRGE | virge
S3 Savage | savage, сэвидж, s3 savage 3d | 0.002 | S3 Savage | savage, savage 3d
Trident | трайдент, trident tgui, tgui | 0.002 | Trident TGUI | trident, tgui
Cirrus Logic | циррус логик, cirrus, gd5446 | 0.0025 | Cirrus Logic GD | cirrus logic, cirrus
Tseng ET4000 | tseng, et4000, тсенг, et 4000 | 0.0012 | Tseng ET4000 | tseng, et4000
Oak Technology | oak, оак | 0.0006 | Oak Technology | oak
Number Nine | number 9, imagine 128, намбер найн | 0.0008 | Number Nine Imagine 128 | number 9, imagine 128
Hercules | геркулес, hercules graphics, hercules graphics card, hgc | 0.005 | Hercules Graphics Card | hercules, hgc
CGA | цга, cga adapter, color graphics adapter | 0.01 | CGA | color graphics adapter
EGA | ега, enhanced graphics adapter | 0.01 | EGA | enhanced graphics adapter
VGA | вга, video graphics array, vga adapter | 0.02 | VGA | video graphics array
MDA | мда, monochrome display adapter | 0.004 | MDA | monochrome display adapter
Larrabee | лэрэби, ларраби, intel larrabee, xeon phi, ксеон фай | 0.0015 | Larrabee | intel larrabee, xeon phi
Vega | вега, radeon vega, vega 64, vega 56, radeon vii, radeon 7 | 0.012 | Radeon Vega | vega, vega 64, radeon vii
Fury | fury x, фьюри, radeon fury, r9 fury | 0.003 | Radeon Fury | fury x, r9 fury
Polaris | полярис, radeon polaris | 0.003 | Polaris | radeon polaris
Instinct | инстинкт, amd instinct, mi300, mi300x, mi250, mi100 | 0.012 | AMD Instinct | instinct, mi300, mi300x
FirePro | файерпро, fire pro, amd firepro | 0.004 | FirePro | fire pro, amd firepro
Radeon Pro | радеон про, radeon pro w, amd radeon pro | 0.003 | Radeon Pro | amd radeon pro
Ryzen Graphics | radeon graphics, vega graphics, igpu, встроенная графика, встроенная видеокарта | 0.008 | Radeon Graphics | integrated graphics, igpu, vega graphics
Radeon 780M | 780m, радеон 780m, 890m, radeon 890m | 0.0008 | Radeon 780M | 780m
GT 710 | gt710, гт 710, gt 730, gt730, гт 730 | 0.01 | GT 710 | gt710, gt 730
GT 1030 | gt1030, гт 1030 | 0.006 | GT 1030 | gt1030
GTX 1650 | gtx1650, гтх 1650, 1650 | 0.02 | GTX 1650 | gtx1650, 1650
GTX 970 | gtx970, гтх 970, 970 | 0.012 | GTX 970 | gtx970, 970
GTX 980 | gtx980, 980 ti, gtx 980 ti, гтх 980 | 0.008 | GTX 980 | gtx980, 980 ti
GTX 750 Ti | gtx750ti, 750 ti, гтх 750 ти, gtx 750 | 0.008 | GTX 750 Ti | gtx750ti, 750 ti
GTX 480 | gtx480, гтх 480, fermi, ферми | 0.008 | GTX 480 | gtx480, fermi
GTX Titan | gtx titan, титан gtx | 0.003 | GTX Titan |
9800 GT | 9800gt, geforce 9800 gt, 8800 gt, 8800gt, 8800 gtx | 0.008 | GeForce 9800 GT | 9800gt, 8800 gt, 8800gt
GeForce 4 Ti | geforce4 ti, ti 4200, geforce 4 mx, geforce4 mx | 0.003 | GeForce4 Ti | geforce 4 ti, ti 4200
GeForce FX | geforce fx 5800, fx 5800, 5900 ultra, geforce 5 | 0.004 | GeForce FX | fx 5800, geforce fx 5800
RTX 2080 | rtx2080, 2080, 2080 ti, rtx 2080 ti, ртх 2080 | 0.03 | RTX 2080 | rtx2080, 2080
RTX 5090 | rtx5090, 5090 | 0.012 | RTX 5090 | rtx5090, 5090
Jetson | джетсон, nvidia jetson, jetson nano, jetson orin | 0.006 | Jetson | nvidia jetson, jetson nano
Tegra | тегра, nvidia tegra, tegra x1 | 0.005 | Tegra | nvidia tegra
Hopper | хоппер, nvidia hopper | 0.003 | Hopper | nvidia hopper
Ampere | ампер, nvidia ampere | 0.004 | Ampere | nvidia ampere
TPU | тпу, tensor processing unit, google tpu, tpu v4 | 0.004 | Google TPU | tpu, tensor processing unit
Moore Threads | мур тредс, moore threads mtt | 0.0008 | Moore Threads | mtt s80
Baikal | байкал графика, baikal-m | 0.0008 | Baikal GPU | baikal
Elbrus | эльбрус, mcst r1000, mcst | 0.0008 | MCST Elbrus GPU | elbrus
Imagination | imagination technologies, имеджинейшн | 0.0006 | Imagination GPU | imagination technologies
"""
R2 = "\n".join(l for l in R2.splitlines() if l.strip())
R2 = "\n".join(l for l in R2.splitlines() if l.strip() and not l.rstrip().endswith("| | | |"))
ROWS2 = [
    ("cpu", "это процессор, а не видеокарта", "a CPU, not a graphics card"),
    ("ryzen", "это процессор, а не видеокарта", "a CPU, not a graphics card"),
    ("core i7", "это процессор, а не видеокарта", "a CPU, not a graphics card"),
    ("cuda", "это технология вычислений, а не видеокарта", "a computing platform, not a graphics card"),
    ("nvidia", "нужна линейка или модель, а не компания", "a line or a model is needed, not the company"),
    ("amd", "нужна линейка или модель, а не компания", "a line or a model is needed, not the company"),
    ("directx", "это программный интерфейс, а не видеокарта", "a software interface, not a graphics card"),
    ("видеокарта", "нужно назвать линейку или модель", "graphics card", "name a line or a model"),
    ("gpu", "нужно назвать линейку или модель", "name a line or a model"),
]

# ---------------- i23r3 company or product with AI in name ----------------
# Golden: en.wikipedia.org/wiki/Sakana_AI (read 2026-12-31): "The company was founded in 2023 by David Ha, Llion Jones and
# Ren Ito." and "The company's name is derived from the Japanese word for fish."
GOLDEN_R3 = ("Sakana AI", "название японской ИИ-компании, основанной в 2023 году, происходит от японского слова «рыба»: это отсылка к стае рыб, которая из простых правил складывается в единое целое",
             "this Japanese AI company, founded in 2023, takes its name from the Japanese word for fish, an analogy for a school of fish forming a coherent whole from simple rules")
R3 = """
OpenAI | опенэйай, опен ай, оупен эй ай, openai, опенаи | 0.28 | OpenAI | open ai
Character.AI | character ai, character.ai, кэрактер аи, характер аи, c.ai, cai | 0.025 | Character.AI | character ai, c.ai
Stability AI | стабилити аи, stability, stable diffusion company | 0.025 | Stability AI | stability
Mistral AI | mistral, мистраль, мистрал аи, мистраль аи, мистрал | 0.04 | Mistral AI | mistral
Hugging Face | | | |
Perplexity AI | perplexity, перплексити, перплексити аи | 0.03 | Perplexity AI | perplexity
Anthropic | | | |
DeepMind | | | |
xAI | икс эй ай, x ai, grok company | 0.025 | xAI | x ai
Inflection AI | inflection, pi ai, инфлекшн | 0.008 | Inflection AI | inflection
Cohere | | | |
AI21 Labs | ai21, ай21 лабс, ai 21, jurassic | 0.006 | AI21 Labs | ai21, ai 21
Scale AI | scale, скейл аи, скейл ай | 0.015 | Scale AI | scale
Hugging Face AI | | | |
Midjourney | | | |
Runway AI | | | |
Jasper AI | jasper, джаспер, джаспер аи | 0.008 | Jasper AI | jasper
Copy.ai | copy ai, копи аи, copyai | 0.004 | Copy.ai | copy ai
Writesonic | | | |
AI Dungeon | ai dungeon, эй ай данжен, ай данжен, ии данжен, аи данжен | 0.012 | AI Dungeon | aidungeon
Replika AI | | | |
Synthesia AI | | | |
Lensa AI | lensa, ленса, ленса аи | 0.008 | Lensa AI | lensa
Suno AI | suno, суно, суно аи | 0.012 | Suno AI | suno
Udio AI | | | |
ElevenLabs | | | |
Adobe Firefly | | | |
Microsoft AI | майкрософт аи, microsoft ai | 0.01 | Microsoft AI |
Google AI | гугл аи, google ai, google ai studio, ai studio | 0.035 | Google AI | google ai studio
Meta AI | мета аи, meta ai, мета ии | 0.04 | Meta AI |
Apple Intelligence | | | |
Amazon AI | | | |
IBM Watson AI | | | |
Intel AI | | | |
NVIDIA AI | nvidia ai, нвидиа аи, nvidia ai enterprise | 0.012 | NVIDIA AI | nvidia ai enterprise
Samsung Gauss AI | | | |
Yandex AI | | | |
SberAI | sber ai, сбер аи, sberai, сберэйай | 0.008 | SberAI | sber ai
Яндекс Алиса AI | | | |
GigaChat AI | | | |
Kandinsky AI | | | |
AI Dungeon 2 | | | |
Clarifai | кларифай, clarifai ai | 0.0015 | Clarifai |
C3 AI | c3.ai, c3 ai, си3 аи, c3ai | 0.004 | C3 AI | c3.ai, c3ai
SoundHound AI | soundhound, саундхаунд | 0.002 | SoundHound AI | soundhound
BigBear.ai | bigbear ai, бигбир аи, big bear ai, bigbear.ai | 0.0012 | BigBear.ai | bigbear ai, big bear ai
SambaNova | | | |
Cerebras | | | |
Groq | | | |
Hugging Face Inc | | | |
AssemblyAI | assembly ai, ассембли аи, assemblyai | 0.003 | AssemblyAI | assembly ai
DataRobot AI | | | |
H2O.ai | h2o ai, эйч ту о аи, h2o, h2oai | 0.008 | H2O.ai | h2o ai, h2o
Dataiku | | | |
Weights & Biases | | | |
Labelbox | | | |
Tabnine | | | |
Codeium | | | |
Replit AI | replit ai, реплит аи | 0.004 | Replit AI |
GitHub Copilot AI | | | |
Notion AI | notion ai, ноушн аи, ноушен аи | 0.015 | Notion AI |
Canva AI | | | |
Grammarly AI | | | |
Otter.ai | otter ai, оттер аи, otter, оттер | 0.008 | Otter.ai | otter ai, otter
Fireflies.ai | fireflies ai, файрфлайс аи, fireflies | 0.003 | Fireflies.ai | fireflies ai, fireflies
Descript | | | |
Beautiful.ai | beautiful ai, бьютифул аи | 0.003 | Beautiful.ai | beautiful ai
Gamma AI | gamma, гамма аи, gamma app | 0.004 | Gamma AI | gamma
Tome AI | | | |
Mem.ai | mem ai, мем аи | 0.0008 | Mem.ai | mem ai
Rewind AI | rewind, ревайнд | 0.0015 | Rewind AI | rewind
Humane AI Pin | humane, ai pin, humane ai pin | 0.004 | Humane AI Pin | ai pin, humane
Rabbit R1 | | | |
Sakana AI | сакана, сакана аи, sakana | 0.0006 | Sakana AI | sakana
Liquid AI | liquid, ликвид аи | 0.0008 | Liquid AI | liquid
Moonshot AI | moonshot, kimi, киму, мунышот, мунъшот | 0.005 | Moonshot AI | moonshot, kimi
Zhipu AI | zhipu, чжипу, zai | 0.0015 | Zhipu AI | zhipu
Baichuan AI | baichuan, байчуань | 0.0008 | Baichuan AI | baichuan
Mistral AI Le Chat | | | |
Aleph Alpha | | | |
Together AI | together, тугезер аи, together.ai | 0.003 | Together AI | together, together.ai
Anyscale | | | |
Lightning AI | lightning, лайтнинг аи, pytorch lightning company | 0.0025 | Lightning AI | lightning
Black Forest Labs | | | |
Ideogram AI | ideogram, идеограм | 0.004 | Ideogram AI | ideogram
Leonardo.Ai | leonardo ai, леонардо аи, leonardo | 0.006 | Leonardo.Ai | leonardo ai, leonardo
Pika AI | | | |
Luma AI | luma, дрим машина, luma ai | 0.004 | Luma AI | luma
Genmo AI | | | |
HeyGen | | | |
D-ID | | | |
Cursor AI | | | |
Magic AI | | | |
Imbue AI | | | |
Adept AI | adept, адепт | 0.0025 | Adept AI | adept
Cognition AI | cognition, devin, девин, когнишн аи | 0.006 | Cognition AI | cognition, devin
Safe Superintelligence | | | |
Thinking Machines | | | |
Reka AI | reka, рэка, река аи | 0.0012 | Reka AI | reka
Sierra AI | | | |
Harvey AI | harvey, харви, харви аи | 0.003 | Harvey AI | harvey
Hippocratic AI | hippocratic, гиппократик аи | 0.0008 | Hippocratic AI | hippocratic
Tempus AI | tempus, темпус аи | 0.0008 | Tempus AI | tempus
Insilico Medicine AI | | | |
Mobileye AI | | | |
SenseTime AI | | | |
Alibaba Qwen | | | |
iFlytek AI | | | |
Ai Weiwei | | | |
Hello Ai | | | |
Dall-E AI | | | |
CarperAI | carper ai, карпер аи, carperai | 0.0008 | CarperAI | carper ai
EleutherAI | eleuther ai, элеутер аи, eleuther, элеутерай, элеутер | 0.008 | EleutherAI | eleuther ai, eleuther
LAION AI | laion, лайон | 0.003 | LAION | laion ai
Allen Institute for AI | ai2, allen ai, аи2, ai 2, allenai, институт аллена | 0.004 | Allen Institute for AI | ai2, allen ai
OpenAI Codex | | | |
ChatGPT | | | |
Boston Dynamics AI Institute | | | |
Fetch.ai | fetch ai, фетч аи, fetch | 0.003 | Fetch.ai | fetch ai
SingularityNET AI | | | |
Ocean AI | | | |
AI Sweden | ai sweden, эй ай свидэн | 0.0006 | AI Sweden |
Element AI | element ai, элемент аи | 0.0012 | Element AI |
Vicarious AI | | | |
Nnaisense | | | |
Hugging AI | | | |
Palantir AIP | palantir aip, aip, аип, aip palantir | 0.004 | Palantir AIP | aip
Salesforce Einstein AI | | | |
Azure AI | azure ai, азур аи, azure ai studio, azure openai | 0.02 | Azure AI | azure ai studio, azure openai
Vertex AI | vertex, вертекс аи, вертекс ai, google vertex ai | 0.012 | Vertex AI | vertex, google vertex ai
SageMaker AI | | | |
AI Hub | | | |
Watson AI | | | |
Bing AI | bing ai, бинг аи, microsoft bing ai | 0.012 | Bing AI | microsoft bing ai
Snapchat My AI | my ai, snapchat my ai, май аи | 0.006 | My AI | snapchat my ai
Quora Poe AI | | | |
AI Test Kitchen | ai test kitchen, google ai test kitchen | 0.0012 | AI Test Kitchen |
Adobe Sensei AI | | | |
Photoroom AI | | | |
FaceApp AI | | | |
Prisma AI | | | |
Wombo Dream | | | |
Artbreeder AI | | | |
NightCafe AI | | | |
Craiyon AI | craiyon, крайон, dall-e mini | 0.004 | Craiyon | dall-e mini
Wonder AI | | | |
Remini AI | | | |
Crowdsource AI | | | |
Kaggle AI | | | |
Heygen AI | | | |
Hugging Chat | | | |
"""
R3 = "\n".join(l for l in R3.splitlines() if l.strip() and not l.rstrip().endswith("| | | |"))
ROWS3 = [
    ("chatgpt", "в названии нет AI", "the name has no AI in it"),
    ("gemini", "в названии нет AI", "the name has no AI in it"),
    ("claude", "в названии нет AI", "the name has no AI in it"),
    ("midjourney", "в названии нет AI", "the name has no AI in it"),
    ("copilot", "в названии нет AI", "the name has no AI in it"),
    ("ai", "нужно назвать конкретную компанию или продукт", "name a specific company or product"),
    ("ии", "нужно назвать конкретную компанию или продукт", "name a specific company or product"),
    ("искусственный интеллект", "нужно назвать конкретную компанию или продукт", "artificial intelligence", "name a specific company or product"),
    ("kinder", "это не про искусственный интеллект", "not about artificial intelligence"),
]

# ---------------- i23r4 open data source ----------------
# Golden: en.wikipedia.org/wiki/Common_Crawl (read 2026-12-31): "Common Crawl was founded in 2007 in San Francisco"; it is
# a "nonprofit 501(c)(3) organization that crawls the web"; "capturing 3.1 billion webpages" by April 2023.
GOLDEN_R4 = ("Common Crawl", "некоммерческая организация с 2007 года собирает копии интернета в открытый архив, на данных которого обучали многие языковые модели; в апреле 2023 года она захватывала 3,1 миллиарда страниц",
             "a nonprofit that has crawled the web into an open archive since 2007; many language models were trained on its data, and by April 2023 it was capturing 3.1 billion webpages")
R4 = """
Kaggle | кэггл, каггл, kaggle datasets, kaggle dataset | 0.3 | Kaggle | kaggle datasets
data.gov | datagov, дата гов, data gov, data.gov.us | 0.03 | data.gov | datagov, data gov
UCI Machine Learning Repository | uci, uci ml, uci repository, ю си ай, uci machine learning | 0.12 | UCI Machine Learning Repository | uci, uci ml repository
Hugging Face Datasets | hugging face, huggingface, хаггингфейс, хагинг фейс, hf datasets, huggingface datasets, хаггинг фейс | 0.07 | Hugging Face Datasets | hugging face, huggingface
Google Dataset Search | dataset search, гугл датасет сёрч, google datasets | 0.03 | Google Dataset Search | dataset search
data.gov.uk | data gov uk, датагов юк | 0.012 | data.gov.uk | data gov uk
data.europa.eu | europa data, european data portal, европейский портал данных | 0.008 | data.europa.eu | european data portal
Open Data Portal Moscow | data.mos.ru, mos.ru data, данные москвы, портал открытых данных москвы, открытые данные москвы, data mos ru | 0.015 | Moscow Open Data Portal | data.mos.ru
Росстат | rosstat, федеральная служба государственной статистики, росстат данные | 0.012 | Rosstat | rosstat data
data.gov.ru | opendata.gov.ru, портал открытых данных рф, открытые данные рф | 0.012 | data.gov.ru | opendata.gov.ru
World Bank Open Data | world bank, всемирный банк, data.worldbank.org, worldbank, world bank data | 0.04 | World Bank Open Data | world bank, data.worldbank.org
Eurostat | евростат, eurostat database | 0.02 | Eurostat | eurostat database
OECD Data | oecd, оэср, data.oecd.org, oecd stat | 0.012 | OECD Data | oecd, data.oecd.org
IMF Data | imf, мвф, международный валютный фонд, imf data | 0.008 | IMF Data | imf
UN Data | un data, данные оон, data.un.org, ооо данные, united nations data | 0.015 | UN Data | data.un.org, united nations data
Our World in Data | owid, ourworldindata, our world in data owid, наш мир в данных | 0.02 | Our World in Data | owid, ourworldindata
Wikipedia dumps | wikipedia dump, дамп википедии, wikimedia dumps, wikipedia | 0.02 | Wikipedia dumps | wikipedia dump, wikimedia dumps
Wikidata | викиданные, wiki data, wikidata sparql | 0.012 | Wikidata | wiki data
OpenStreetMap | osm, опенстритмап, опен стрит мап, open street map, openstreetmap data | 0.03 | OpenStreetMap | osm, open street map
GH Archive | gharchive, gh archive | 0.001 | GH Archive | gharchive
Common Crawl | коммон кроул, common crawl corpus, commoncrawl, кроул | 0.002 | Common Crawl | commoncrawl, common crawl corpus
Internet Archive | archive.org, веб-архив, интернет архив, wayback machine, вейбэк машин, archive org | 0.03 | Internet Archive | archive.org, wayback machine
Zenodo | зенодо, зенодо cern | 0.006 | Zenodo |
figshare | фигшер, фигшар, figshare data | 0.003 | figshare |
Dryad | драйад, dryad digital repository | 0.001 | Dryad | dryad digital repository
Harvard Dataverse | dataverse, датаверс, гарвард датаверс | 0.0025 | Harvard Dataverse | dataverse
OpenML | опенмл, open ml, openml.org | 0.008 | OpenML | open ml
Papers with Code | paperswithcode, пейперс виз код, papers with code datasets | 0.008 | Papers with Code | paperswithcode
Awesome Public Datasets | awesome public datasets, awesome datasets | 0.0025 | Awesome Public Datasets | awesome datasets
Data World | data.world, дата ворлд, dataworld | 0.003 | data.world | dataworld, data world
AWS Open Data | aws open data registry, registry of open data on aws, aws public datasets, aws datasets | 0.012 | AWS Open Data | aws public datasets, registry of open data on aws
Google BigQuery Public Datasets | bigquery public datasets, bigquery, бигквери публичные датасеты, bigquery datasets | 0.012 | BigQuery Public Datasets | bigquery, bigquery datasets
Azure Open Datasets | azure open datasets, azure datasets | 0.002 | Azure Open Datasets | azure datasets
NASA Open Data | nasa, наса данные, data.nasa.gov, nasa data, nasa earthdata, earthdata | 0.02 | NASA Open Data | nasa, data.nasa.gov, earthdata
NOAA | нооа, noaa data, noaa climate data, climate data online | 0.012 | NOAA | noaa data
Copernicus | коперникус, copernicus open access hub, sentinel hub, sentinel | 0.008 | Copernicus | copernicus open access hub, sentinel
USGS Earth Explorer | usgs, earth explorer, геологическая служба сша | 0.004 | USGS Earth Explorer | usgs
Landsat | лэндсат, ландсат | 0.003 | Landsat |
ImageNet | имиджнет, имаджнет, image net, imagenet dataset | 0.04 | ImageNet | image net
MNIST | мнист, mnist dataset | 0.03 | MNIST | mnist dataset
CIFAR-10 | cifar10, сифар10, cifar 10, cifar, cifar-100, cifar100 | 0.02 | CIFAR-10 | cifar10, cifar, cifar-100
COCO | коко, ms coco, microsoft coco, coco dataset | 0.012 | COCO | ms coco, microsoft coco
Open Images | open images dataset, openimages, google open images | 0.006 | Open Images | openimages
LibriSpeech | либриспич, libri speech | 0.0012 | LibriSpeech | libri speech
Common Voice | коммон войс, mozilla common voice | 0.003 | Common Voice | mozilla common voice
Project Gutenberg | гутенберг, проект гутенберг, gutenberg | 0.012 | Project Gutenberg | gutenberg
Stack Exchange Data Dump | stack exchange dump, stackoverflow dump, stack overflow data dump, stackexchange data | 0.003 | Stack Exchange Data Dump | stack exchange dump, stack overflow data dump
Reddit Pushshift | pushshift, пушшифт, reddit dump | 0.002 | Pushshift | reddit pushshift, pushshift reddit
Yelp Open Dataset | yelp dataset, yelp, йелп | 0.004 | Yelp Open Dataset | yelp dataset, yelp
MovieLens | мувилинс, movie lens, movielens dataset | 0.012 | MovieLens | movie lens
Netflix Prize | netflix prize dataset, нетфликс приз | 0.003 | Netflix Prize dataset | netflix prize
IMDb Datasets | imdb, имдб, imdb dataset, imdb data | 0.012 | IMDb Datasets | imdb, imdb dataset
Titanic | титаник, titanic dataset, titanic kaggle | 0.04 | Titanic dataset | titanic
Iris | ирис, iris dataset, ирисы фишера, iris fisher, датасет iris | 0.04 | Iris dataset | iris, fisher iris
Boston Housing | boston housing dataset, boston, бостон, bostonhousing | 0.004 | Boston Housing | boston, boston housing dataset
Gapminder | гэпмайндер, гапмайндер | 0.01 | Gapminder |
Statista | статиста | 0.004 | Statista |
Pew Research Center | pew, пью, pew research | 0.003 | Pew Research Center | pew
Census Bureau | census, перепись, us census, census.gov, us census bureau | 0.012 | US Census Bureau | census, census.gov
Data.gov.in | data gov in, data.gov.in | 0.0012 | data.gov.in | data gov in
Open Data Canada | open canada, открытые данные канады, open.canada.ca | 0.0008 | Open Government Canada | open canada
Data.gouv.fr | data gouv, data.gouv.fr, data gouv fr | 0.001 | data.gouv.fr | data gouv
GovData | govdata.de, govdata de, германия открытые данные | 0.0006 | GovData | govdata.de
Data.gov.au | data gov au, data.gov.au | 0.0006 | data.gov.au | data gov au
NYC Open Data | nyc open data, нью-йорк открытые данные, opendata.cityofnewyork.us | 0.006 | NYC Open Data | opendata.cityofnewyork.us
London Datastore | лондон датастор, london data store | 0.0008 | London Datastore | london data store
Open Data Kazakhstan | | | |
Центральный банк РФ | cbr, банк россии данные, цб рф, цб, cbr.ru | 0.004 | Bank of Russia | cbr, cbr.ru
Гос услуги данные | | | |
Яндекс Датасеты | yandex datasets, яндекс датасеты, yandex dataset search | 0.004 | Yandex Datasets | yandex dataset search
Sber Datasets | | | |
Open Data Science | ods, одс, ods.ai, open data science community | 0.012 | Open Data Science | ods, ods.ai
Data Hub | datahub.io, датахаб, datahub | 0.003 | DataHub | datahub.io
Awesome Data | | | |
FiveThirtyEight data | fivethirtyeight, 538, файв тёрти эйт, five thirty eight, 538 data | 0.006 | FiveThirtyEight data | fivethirtyeight, 538
Tidy Tuesday | tidytuesday, тайди тьюздей | 0.002 | TidyTuesday | tidy tuesday
Google Trends | гугл тренды, trends, google trends data | 0.012 | Google Trends | trends
Data Is Plural | data is plural, dataisplural | 0.0008 | Data Is Plural | dataisplural
CERN Open Data | cern open data, opendata.cern.ch, cern, церн | 0.006 | CERN Open Data | cern, opendata.cern.ch
Hubble Legacy Archive | hubble, хаббл, mast, hubble data | 0.0008 | Hubble Legacy Archive | hubble, mast
Sloan Digital Sky Survey | sdss, слоан, sloan | 0.0012 | Sloan Digital Sky Survey | sdss
Gaia Archive | gaia, гайя, esa gaia, gaia data | 0.0012 | Gaia Archive | gaia, esa gaia
NCBI GenBank | ncbi, genbank, ген банк, геном человека, ensembl, 1000 genomes | 0.003 | NCBI GenBank | ncbi, genbank, ensembl
Protein Data Bank | pdb, rcsb, rcsb pdb, банк белков, pdb банк | 0.003 | Protein Data Bank | pdb, rcsb
"""
R4 = "\n".join(l for l in R4.splitlines() if l.strip() and not l.rstrip().endswith("| | | |"))
ROWS4 = [
    ("google", "это поисковик, а не источник открытых данных", "a search engine, not an open data source"),
    ("yandex", "это поисковик, а не источник открытых данных", "a search engine, not an open data source"),
    ("excel", "это программа, а не источник данных", "software, not a data source"),
    ("csv", "это формат файла, а не источник данных", "a file format, not a data source"),
    ("json", "это формат файла, а не источник данных", "a file format, not a data source"),
    ("sql", "это язык запросов, а не источник данных", "a query language, not a data source"),
    ("открытые данные", "нужно назвать конкретный источник", "open data", "name a specific source"),
    ("датасет", "нужно назвать конкретный источник", "dataset", "name a specific source"),
    ("база данных", "нужно назвать конкретный источник", "database", "name a specific source"),
]

# ---------------- i23r5 version control system ----------------
# Golden: en.wikipedia.org/wiki/Source_Code_Control_System (read 2026-12-31): "originally developed at Bell Labs beginning
# in late 1972 by Marc Rochkind"; "In 1972, Marc Rochkind developed SCCS in SNOBOL4 at Bell Labs" (rewritten in C in 1973).
GOLDEN_R5 = ("SCCS", "одна из самых первых систем контроля версий: Марк Рочкинд начал её в Bell Labs в 1972 году и сначала написал на языке SNOBOL4, а в 1973 году переписал на C",
             "one of the very first version control systems: Marc Rochkind began it at Bell Labs in 1972, first wrote it in SNOBOL4 and rewrote it in C in 1973")
R5 = """
Git | гит, git scm, гит система | 0.32 | Git | git scm
SVN | subversion, сабверсия, свн, svn subversion, апач сабверсия, esvn | 0.16 | SVN | subversion, apache subversion
Mercurial | меркуриал, hg, меркуриэл, ртуть, mercurial hg | 0.08 | Mercurial | hg
CVS | цвс, concurrent versions system, сиви эс | 0.04 | CVS | concurrent versions system
Perforce | перфорс, perforce helix, helix core, p4, перфорс helix core | 0.03 | Perforce | helix core, p4, perforce helix
Team Foundation Version Control | tfvc, tfs, team foundation server, тфс, тфвс, azure devops server | 0.015 | Team Foundation Version Control | tfvc, tfs, team foundation server
Visual SourceSafe | vss, sourcesafe, source safe, визуал сорс сейф, vss microsoft | 0.012 | Visual SourceSafe | vss, sourcesafe
BitKeeper | биткипер, bit keeper | 0.008 | BitKeeper | bit keeper
Bazaar | базар, bzr, bazaar vcs, базар vcs | 0.01 | Bazaar | bzr
Darcs | дарс, darcs vcs | 0.006 | Darcs |
Fossil | фоссил, fossil scm, fossil vcs | 0.003 | Fossil | fossil scm
Monotone | монотон, monotone vcs | 0.0012 | Monotone |
GNU Arch | arch, tla, гну арч, tla arch | 0.001 | GNU Arch | tla, arch
Plastic SCM | plastic, пластик scm, пластик, unity version control | 0.004 | Plastic SCM | plastic, unity version control
ClearCase | клиркейс, clear case, ibm clearcase, rational clearcase | 0.008 | ClearCase | clear case, ibm clearcase
RCS | рцс, revision control system | 0.005 | RCS | revision control system
SCCS | сксс, source code control system, сикс | 0.002 | SCCS | source code control system
PVCS | пвкс, pvcs version manager, polytron version control system | 0.002 | PVCS | polytron version control system
StarTeam | стартим, star team, borland starteam | 0.003 | StarTeam | star team, borland starteam
Synergy | синерджи, ibm synergy, telelogic synergy, rational synergy | 0.0008 | Synergy | telelogic synergy
Rational Team Concert | rtc, ibm rtc, ibm rational team concert | 0.0012 | Rational Team Concert | rtc
AccuRev | аккурев, accu rev | 0.001 | AccuRev | accu rev
Vault | sourcegear vault, вольт, vault sourcegear | 0.0012 | SourceGear Vault | vault
Veracity | веросити, sourcegear veracity | 0.0006 | Veracity | sourcegear veracity
CVSNT | цвснт, cvs nt | 0.0012 | CVSNT | cvs nt
SVK | свк, svk vcs | 0.0008 | SVK |
Codeville | кодевиль, кодвилл | 0.0006 | Codeville |
Surround SCM | сурраунд, surround, seapine surround | 0.0008 | Surround SCM | surround, seapine surround
Alienbrain | алиенбрейн, avid alienbrain | 0.0006 | Alienbrain | avid alienbrain
Diversion | диверженс, diversion vcs, diversion cloud | 0.0006 | Diversion | diversion vcs
CA Harvest | harvest scm, харвест, ca software change manager | 0.0008 | CA Harvest | harvest, harvest scm
MKS Integrity | mks source integrity, mks, мкс интегрити | 0.0006 | MKS Integrity | mks, mks source integrity
Dimensions CM | serena dimensions, dimensions, серена | 0.0008 | Dimensions CM | serena dimensions
Vesta | веста, vesta scm | 0.0006 | Vesta | vesta scm
Pijul | пижул, пиджул | 0.0015 | Pijul |
Sapling | сапллинг, sapling scm, sapling vcs | 0.002 | Sapling | sapling scm
Jujutsu | jj, джуджутсу, jujutsu vcs, jj vcs | 0.0025 | Jujutsu | jj, jujutsu vcs
Breezy | breezy vcs, бризи, brz | 0.0008 | Breezy | breezy vcs
Subversion Edge | | | |
Gerrit | геррит, gerrit code review | 0.003 | Gerrit | gerrit code review
Gitea | гитеа, гити, gitea git | 0.004 | Gitea |
GitLab | гитлаб, gitlab vcs | 0.01 | GitLab | gitlab vcs
GitHub | гитхаб, github vcs | 0.01 | GitHub | github vcs
Bitbucket | битбакет, bit bucket | 0.006 | Bitbucket | bit bucket
Gitolite | гитолайт | 0.0008 | Gitolite |
Mercurial Queues | | | |
Git LFS | лфс, git large file storage, gitlfs | 0.0012 | Git LFS | git large file storage
DVC | двц, data version control, dvc data | 0.012 | DVC | data version control
lakeFS | лейкфс, lake fs | 0.0008 | lakeFS | lake fs
Pachyderm | пахидерм | 0.0008 | Pachyderm |
Dolt | долт, dolt db | 0.0012 | Dolt | dolt db
Git-annex | git annex, гит аннекс | 0.0008 | git-annex | git annex
Mercurial-Git | | | |
Google Piper | piper, пайпер, google piper vcs | 0.0012 | Google Piper | piper
Git Virtual File System | gvfs, vfs for git, virtfs | 0.0006 | VFS for Git | gvfs
Microsoft Source Depot | source depot, сорс депо | 0.0006 | Source Depot | microsoft source depot
Sun TeamWare | teamware, тимвар, sun teamware | 0.0006 | TeamWare | sun teamware
Code Co-op | code co op, code coop, кодкооп | 0.0006 | Code Co-op | code co op
Aegis | эгис, aegis vcs | 0.0006 | Aegis | aegis vcs
Meister | | | |
Oracle Designer | | | |
Dropbox | дропбокс | 0.006 | Dropbox | drop box
Google Docs history | | | |
Time Machine | тайм машин, time machine apple | 0.002 | Time Machine | apple time machine
Wiki history | | | |
Copy of files | | | |
Файлы с суффиксом final | final, финал, final_final, doc_final_v2, _final | 0.012 | final_v2 | final, final final, doc_final_v2
"""
R5 = "\n".join(l for l in R5.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and not l.startswith(("Dropbox |", "Time Machine |", "Файлы с суффиксом", "GitLab |", "GitHub |", "Bitbucket |", "Gitea |", "Gitolite |", "Gerrit |")))
ROWS5 = [
    ("github", "это сервис хостинга репозиториев, а не сама система контроля версий", "a repository hosting service, not a version control system itself"),
    ("gitlab", "это сервис хостинга репозиториев, а не сама система контроля версий", "a repository hosting service, not a version control system itself"),
    ("bitbucket", "это сервис хостинга репозиториев, а не сама система контроля версий", "a repository hosting service, not a version control system itself"),
    ("docker", "это контейнеры, а не система контроля версий", "containers, not a version control system"),
    ("jira", "это трекер задач, а не система контроля версий", "an issue tracker, not a version control system"),
    ("jenkins", "это сервер сборки, а не система контроля версий", "a build server, not a version control system"),
    ("dropbox", "это облачное хранилище, а не система контроля версий", "cloud storage, not a version control system"),
    ("vcs", "нужно назвать конкретную систему", "version control", "name a specific system"),
    ("система контроля версий", "нужно назвать конкретную систему", "version control system", "name a specific system"),
]

# ---------------- i23r6 online learning platform ----------------
# Golden: en.wikipedia.org/wiki/PLATO_(computer_system) (read 2026-12-31): "Starting in 1960, it ran on the University of
# Illinois's ILLIAC I computer."; it "was the first generalized computer-assisted instruction system."
GOLDEN_R6 = ("PLATO", "система обучения через компьютер, которая с 1960 года работала на машине ILLIAC I в Университете Иллинойса и считается первой универсальной системой компьютерного обучения",
             "a computer-based teaching system that ran on the ILLIAC I at the University of Illinois starting in 1960; it was the first generalized computer-assisted instruction system")
R6 = """
Coursera | курсера, курсэра, coursera org | 0.3 | Coursera | coursera org
Udemy | юдеми, удеми, юдемми, udemy courses | 0.17 | Udemy | udemy courses
Stepik | степик, stepik.org, степик орг | 0.1 | Stepik | stepik.org
edX | эдикс, едх, edx org, edx.org | 0.06 | edX | edx.org
Khan Academy | академия хана, хан академи, khan, хана | 0.06 | Khan Academy | khan
Codecademy | кодакадеми, кодекадеми, code academy, кодэкэдэми | 0.05 | Codecademy | code academy
Skillbox | скиллбокс, skill box | 0.04 | Skillbox | skill box
Яндекс Практикум | yandex practicum, практикум, яндекс.практикум, ya praktikum, практикум яндекс | 0.07 | Yandex Practicum | practicum, yandex.practicum
Нетология | netology, нетология курсы | 0.04 | Netology | netology courses
GeekBrains | гикбрейнс, гикбрэйнс, geek brains, гикбрейнз | 0.045 | GeekBrains | geek brains
Hexlet | хекслет, hexlet.io | 0.012 | Hexlet | hexlet.io
Skyeng | скайенг, скай энг, skyeng.ru | 0.012 | Skyeng | sky eng
Duolingo | дуолинго, дуолинго приложение, duo, дуо | 0.05 | Duolingo | duo
LeetCode | литкод, литкод, leet code, леткод | 0.08 | LeetCode | leet code
HackerRank | хакерранк, хакер ранк, hacker rank | 0.04 | HackerRank | hacker rank
Codewars | кодварс, код варс, code wars | 0.03 | Codewars | code wars
Codeforces | кодфорсес, кодфорсез, код форсес, code forces | 0.025 | Codeforces | code forces
freeCodeCamp | фрикодкэмп, free code camp, фрикодкемп, fcc | 0.04 | freeCodeCamp | free code camp, fcc
Pluralsight | плюралсайт, плюрал сайт, plural sight | 0.015 | Pluralsight | plural sight
LinkedIn Learning | linkedin, linkedin learning lynda, линкедин лёрнинг, lynda, линда, lynda.com | 0.02 | LinkedIn Learning | lynda, lynda.com
DataCamp | датакемп, дата кэмп, data camp | 0.02 | DataCamp | data camp
Udacity | юдасити, удасити | 0.03 | Udacity |
Skillshare | скилшер, скиллшер, skill share | 0.008 | Skillshare | skill share
MasterClass | мастеркласс, master class, мастер класс | 0.008 | MasterClass | master class
Brilliant | бриллиант, brilliant.org, брилиант | 0.008 | Brilliant | brilliant.org
Codeacademy Pro | | | |
Treehouse | трихаус, team treehouse, tree house | 0.004 | Treehouse | team treehouse
Frontend Masters | frontend masters, фронтенд мастерс | 0.004 | Frontend Masters |
Egghead | эгхед, egghead.io, егхед | 0.002 | Egghead | egghead.io
Laracasts | ларакастс, лара каст | 0.0012 | Laracasts |
Educative | эдьюкатив, educative.io | 0.003 | Educative | educative.io
Exercism | эксерсизм, exercism.io | 0.003 | Exercism | exercism.io
Kaggle Learn | kaggle courses, каггл лёрн, kaggle learn courses | 0.008 | Kaggle Learn | kaggle courses
fast.ai | fastai, фастаи, фаст аи, fast ai | 0.012 | fast.ai | fastai, fast ai
DeepLearning.AI | deeplearning ai, deeplearningai, дипленинг эй ай, deeplearning.ai | 0.008 | DeepLearning.AI | deeplearning ai, deeplearningai
MIT OpenCourseWare | ocw, mit ocw, опенкорсвэр, mit open courseware, opencourseware | 0.012 | MIT OpenCourseWare | ocw, mit ocw
Stanford Online | stanford, стэнфорд, стэнфорд онлайн | 0.006 | Stanford Online | stanford
Harvard CS50 | cs50, цс50, cs 50, cs50x, кс50, harvard cs50 course | 0.03 | CS50 | cs50, cs50x, harvard cs50
Open University | open university, опен юниверсити, the open university | 0.003 | Open University | the open university
FutureLearn | футурлёрн, future learn | 0.006 | FutureLearn | future learn
Alison | элисон, alison.com | 0.002 | Alison | alison.com
Canvas | канвас, canvas lms, instructure canvas | 0.003 | Canvas LMS | canvas
Moodle | мудл, мудль, moodle lms | 0.02 | Moodle | moodle lms
Blackboard | блэкборд, блекборд | 0.006 | Blackboard |
Google Classroom | гугл класс, google класс, гугл классрум | 0.012 | Google Classroom |
Microsoft Learn | майкрософт лёрн, ms learn, microsoft learn docs | 0.012 | Microsoft Learn | ms learn
Google Cloud Skills Boost | qwiklabs, квиклабс, cloud skills boost, skills boost | 0.003 | Google Cloud Skills Boost | qwiklabs, skills boost
AWS Skill Builder | skill builder, aws training, aws skillbuilder | 0.004 | AWS Skill Builder | skill builder
Cisco Networking Academy | netacad, нетакад, cisco netacad, cisco academy | 0.008 | Cisco Networking Academy | netacad, cisco netacad
Oracle Academy | oracle learning, oracle university, oracle academy learn | 0.002 | Oracle University | oracle academy
Coding Dojo | кодинг додзё, codingdojo | 0.0008 | Coding Dojo | codingdojo
Le Wagon | ле вагон, lewagon | 0.0012 | Le Wagon | lewagon
General Assembly | дженерал ассембли, ga | 0.004 | General Assembly | ga
Springboard | спрингборд | 0.003 | Springboard |
Thinkful | синкфул | 0.0012 | Thinkful |
Lambda School | lambda school, bloom institute of technology, ламбда скул, bloomtech | 0.0015 | Lambda School | bloomtech
Hyperskill | гиперскилл, hyperskill.org | 0.008 | Hyperskill | hyperskill.org
JetBrains Academy | jetbrains academy, джетбрейнс академи, jb academy | 0.012 | JetBrains Academy | jb academy
Sololearn | соло лёрн, sololearn app, сололёрн | 0.008 | SoloLearn | sololearn app
Mimo | мимо, mimo app | 0.001 | Mimo |
Grasshopper | граcхоппер, grasshopper google, grasshopper app | 0.0012 | Grasshopper | grasshopper google
Code.org | code org, код орг, кодорг, hour of code, час кода | 0.012 | Code.org | code org, hour of code
Scratch | скретч, scratch mit, scratch.mit.edu | 0.02 | Scratch | scratch mit
Tynker | тинкер | 0.001 | Tynker |
Kodland | кодлэнд, кодленд | 0.004 | Kodland |
Алгоритмика | algorithmics, algoritmika, алгоритмика курсы | 0.004 | Algorithmics | algoritmika
Учи.ру | uchi.ru, учи ру, учи.ру | 0.008 | Uchi.ru | uchi ru
Фоксфорд | foxford, фокс форд, foxford.ru | 0.006 | Foxford | foxford.ru
Универсариум | universarium, универсариум.орг | 0.002 | Universarium |
Открытое образование | openedu, openedu.ru, национальная платформа открытого образования, нпоо | 0.012 | OpenEdu | openedu.ru
Лекториум | lektorium, лекториум.тв, lektorium.tv | 0.002 | Lektorium | lektorium.tv
ИНТУИТ | intuit, интуит.ру, intuit.ru | 0.012 | INTUIT | intuit.ru
Тинькофф Образование | tinkoff education, t-bank education, т-образование, т образование, tbank education | 0.004 | T-Education | tinkoff education
Skillfactory | skill factory, скилфактори, скиллфэктори | 0.012 | SkillFactory | skill factory
Eduson | эдусон | 0.002 | Eduson |
Otus | отус | 0.012 | Otus |
Rebrain | ребрейн | 0.001 | Rebrain |
SkyPro | скайпро, sky pro | 0.004 | SkyPro | sky pro
Kata Academy | ката академия, kata | 0.0012 | Kata Academy | kata
Академия Яндекса | yandex academy, школа анализа данных, шад, яндекс академия, yandex school of data analysis, shad | 0.012 | Yandex Academy | shad, yandex school of data analysis
Школа 21 | school 21, school21, шко́ла 21 | 0.004 | School 21 | school21
Tproger | тпрогер, тип прогер | 0.003 | Tproger |
Хабр Карьера | habr career, хабр курсы, habr courses | 0.003 | Habr Career | habr courses
Mail.ru Technoatom | technoatom, технотрек, технопарк, technopark | 0.0012 | Technoatom | technopark
Xtreme | | | |
Bootcamp | | | |
Sentry | | | |
PLATO | плато, plato iv, plato система, plato iv educational | 0.0008 | PLATO | plato iv
"""
R6 = "\n".join(l for l in R6.splitlines() if l.strip() and not l.rstrip().endswith("| | | |"))
ROWS6 = [
    ("youtube", "это видеохостинг, а не платформа обучения", "a video host, not a learning platform"),
    ("ютуб", "это видеохостинг, а не платформа обучения", "a video host, not a learning platform"),
    ("wikipedia", "это энциклопедия, а не платформа обучения", "an encyclopedia, not a learning platform"),
    ("stack overflow", "это сайт вопросов и ответов, а не платформа обучения", "a Q&A site, not a learning platform"),
    ("github", "это хостинг кода, а не платформа обучения", "code hosting, not a learning platform"),
    ("chatgpt", "это чат-бот, а не платформа обучения", "a chatbot, not a learning platform"),
    ("университет", "нужно назвать конкретную платформу", "university", "name a specific platform"),
    ("курсы", "нужно назвать конкретную платформу", "courses", "name a specific platform"),
    ("платформа", "нужно назвать конкретную платформу", "platform", "name a specific platform"),
]

# ---------------- i23r7 word or name with cyber ----------------
# Golden: en.wikipedia.org/wiki/Cybersyn (read 2026-12-31): "Project Cybersyn was a Chilean economic project developed
# from 1971 to 1973" "during the socialist presidency of Salvador Allende"; "The principal architect of the system was
# British operations research scientist Stafford Beer".
GOLDEN_R7 = ("Cybersyn", "чилийский проект 1971 до 1973 годов при президенте Сальвадоре Альенде: компьютерная сеть для управления экономикой страны, главным архитектором которой был британский учёный Стаффорд Бир",
             "a Chilean project from 1971 to 1973 under President Salvador Allende: a computer network to manage the national economy, whose principal architect was the British scientist Stafford Beer")
R7 = """
Cybersecurity | кибербезопасность, кибер безопасность, cyber security, кибер-безопасность, киберсекьюрити, информационная безопасность | 0.3 | Cybersecurity | cyber security
Cyberpunk | киберпанк, cyberpunk 2077, cyber punk, киберпанк 2077 | 0.2 | Cyberpunk | cyber punk, cyberpunk 2077
Cyberspace | киберпространство, кибер пространство, cyber space | 0.07 | Cyberspace | cyber space
Cyborg | киборг, cyborgs, киборги | 0.07 | Cyborg | cyborgs
Cybertruck | кибертрак, кибертрак, tesla cybertruck, тесла кибертрак, cyber truck | 0.06 | Cybertruck | cyber truck, tesla cybertruck
Cyberbullying | кибербуллинг, кибер буллинг, cyber bullying, кибертравля | 0.025 | Cyberbullying | cyber bullying
Cybercrime | киберпреступность, киберпреступление, cyber crime | 0.025 | Cybercrime | cyber crime
Cyberattack | кибератака, кибер атака, cyber attack, кибератаки | 0.03 | Cyberattack | cyber attack
Cybersport | киберспорт, кибер спорт, esports, cybersports, cyber sport | 0.035 | Cybersport | esports, cybersports
Cybernetics | кибернетика, cybernetic, кибернетический, винер | 0.03 | Cybernetics | cybernetic
Cyberdyne Systems | киберданн, скайнет компания, cyberdyne, киберданн системс, cyberdyne systems terminator | 0.03 | Cyberdyne Systems | cyberdyne
Cyber Monday | кибер понедельник, киберпонедельник, cybermonday | 0.012 | Cyber Monday | cybermonday
Cyberman | киберчеловек, киберман, cybermen, кибермены, доктор кто киберлюди | 0.008 | Cyberman | cybermen
Cyberwar | кибервойна, кибер война, cyber war, cyberwarfare, кибервойны | 0.012 | Cyberwarfare | cyberwar, cyber war
Cyberlocker | киберлокер | 0.0008 | Cyberlocker |
Cybercafe | интернет-кафе, киберкафе, cyber cafe, кибер кафе, cybercafé | 0.006 | Cybercafe | cyber cafe
Cybernetics Society | | | |
Cyber Cats | | | |
Cybersex | кибер секс, киберсекс, cyber sex | 0.004 | Cybersex | cyber sex
Cyberterrorism | кибертерроризм, кибертеррорист, cyber terrorism, кибер терроризм | 0.008 | Cyberterrorism | cyber terrorism
Cyberlaw | киберправо, кибер право, cyber law | 0.003 | Cyberlaw | cyber law
Cyberstalking | киберсталкинг, кибер сталкинг, cyber stalking | 0.003 | Cyberstalking | cyber stalking
Cyberculture | киберкультура, кибер культура, cyber culture | 0.004 | Cyberculture | cyber culture
Cybersquatting | киберсквоттинг, кибер сквоттинг, cyber squatting | 0.003 | Cybersquatting | cyber squatting
Cyberflâneur | | | |
Cyberpunk 2077 | | | |
CyberGhost | киберхост, киберго́ст, киберго́ст vpn, cyber ghost, киберго́ст | 0.004 | CyberGhost | cyber ghost
Cyberduck | кибердак, cyber duck | 0.004 | Cyberduck | cyber duck
CyberPower | киберпауэр, cyber power, cyberpower pc, cyberpowerpc | 0.004 | CyberPower | cyber power
Cyber Knife | кибернож, cyberknife, cyber-knife, кибер нож | 0.003 | CyberKnife | cyber knife
Cyberia | киберия, cyberia game, кибериа, cyberia lair, cyberia playstation | 0.002 | Cyberia | cyberia game
Cyberpatrol | киберпатруль, cyber patrol, кибер патруль | 0.001 | Cyber Patrol | cyberpatrol
Cyber Sleuth | digimon cyber sleuth, cyber sleuth digimon | 0.0008 | Digimon Cyber Sleuth | cyber sleuth
Cybertron | кибертрон, cyber tron, cybertron transformers | 0.004 | Cybertron | cyber tron
Cyber Truck | | | |
Cyberlink | киберлинк, cyber link, powerdvd, cyberlink powerdvd | 0.004 | CyberLink | cyber link, powerdvd
CyberArk | кибераркс, cyber ark, cyberark pam | 0.003 | CyberArk | cyber ark
Cyberoam | кибероам | 0.0006 | Cyberoam |
Cyberdog | киберпёс, cyber dog | 0.001 | Cyberdog | cyber dog
Cyberiad | киберияда, кибериада, cyberiad lem | 0.002 | The Cyberiad | cyberiad
Cyberdemon | кибердемон, cyber demon, doom cyberdemon | 0.0025 | Cyberdemon | cyber demon
CyberLife | киберлайф, cyber life, cyberlife detroit | 0.0012 | CyberLife | cyber life
CyberConnect2 | киберконнект, cyberconnect | 0.0008 | CyberConnect2 | cyberconnect
Cyberdine | | | |
Cyberbully | кибербулли, cyber bully | 0.001 | Cyberbully | cyber bully
Cybercriminal | киберпреступник, кибер преступник, cyber criminal, киберпреступники | 0.012 | Cybercriminal | cyber criminal
Cyber-physical system | киберфизическая система, cps, киберфизические системы, cyber physical system, киберфизический | 0.012 | Cyber-physical system | cps, cyber physical system
Cyber Resilience Act | cra, закон о киберустойчивости, cyber resilience act eu | 0.0008 | Cyber Resilience Act | cra
Cyber Essentials | cyber essentials uk, кибер эссенциалс | 0.0006 | Cyber Essentials | cyber essentials uk
CyberSource | cybersource, киберсорс | 0.0008 | CyberSource | cyber source
Cyber Command | киберкомандование, us cyber command, uscybercom, cybercom | 0.0025 | Cyber Command | cybercom, us cyber command
Cyberspace Administration | cac, киберадминистрация, cyberspace administration of china | 0.0006 | Cyberspace Administration of China | cac
Cyberfeminism | киберфеминизм, cyber feminism | 0.0008 | Cyberfeminism | cyber feminism
Cyberlibertarian | | | |
Cybernanny | | | |
Cybersyn | киберсин, кибер син, cybersyn project, проект киберсин | 0.0008 | Cybersyn | cybersyn project
Cybertext | киберлитература, кибертекст, cyber text | 0.0008 | Cybertext | cyber text
Cybergoth | киберготы, киберготика, cyber goth | 0.0012 | Cybergoth | cyber goth
Cyber Week | | | |
Cyberhunt | | | |
Cybercell | | | |
Cybermen | | | |
Cyber Security Certification | | | |
Cyber threat intelligence | cti, киберразведка, киберугрозы, cyber threat, cyber threats, угрозы кибербезопасности | 0.008 | Cyber threat intelligence | cti, cyber threat
Cyber range | киберполигон, кибер полигон | 0.0012 | Cyber range | cyber range
Cyber kill chain | cyber kill chain lockheed, киберубийственная цепочка, kill chain | 0.0015 | Cyber kill chain | kill chain
Cyber insurance | киберстрахование, кибер страхование, cyber risk insurance | 0.003 | Cyber insurance | cyber risk insurance
Cyberbunker | кибербункер, cyber bunker | 0.0008 | CyberBunker | cyber bunker
Кибердружина | кибердружинники, народная кибердружина | 0.0015 | Cyber militia | cyber druzhina
Киберполиция | кибер полиция, cyber police, cyberpolice, киберполиция украины | 0.003 | Cyber police | cyberpolice
Киберхулиган | | | |
Киберпротектор | | | |
Кибердом | | | |
"""
R7 = "\n".join(l for l in R7.splitlines() if l.strip() and not l.rstrip().endswith("| | | |"))
ROWS7 = [
    ("cyber", "нужно слово или название целиком, а не одна приставка", "кибер", "a whole word or name is needed, not the prefix alone"),
    ("кибер", "нужно слово или название целиком, а не одна приставка", "cyber prefix", "a whole word or name is needed, not the prefix alone"),
    ("hacker", "в слове нет «кибер»", "хакер", "the word does not contain cyber"),
    ("хакер", "в слове нет «кибер»", "hack", "the word does not contain cyber"),
    ("internet", "в слове нет «кибер»", "интернет", "the word does not contain cyber"),
    ("robot", "в слове нет «кибер»", "the word does not contain cyber"),
    ("termination", "в слове нет «кибер»", "the word does not contain cyber"),
]

rare = [
    P("i23r1", "Назовите файловую систему", "Как NTFS или ext4",
      "Name a file system", "Like NTFS or ext4",
      ["файловая система", "система", "fs", "фс"], ["file system", "filesystem", "system", "fs", "the", "a"], R1, ROWS1,
      "Засчитывать файловые системы любой эпохи и платформы: дисковые (NTFS, ext4, APFS), сетевые (NFS, SMB), кластерные и распределённые (HDFS, Ceph), для флеш-памяти (F2FS), старые (FAT12, HPFS, Files-11) и виртуальные (procfs, tmpfs). Разные версии (ext2, ext3, ext4; FAT16, FAT32) считаются разными ответами, а FAT без номера считается FAT32. Операционные системы, менеджеры томов, схемы разметки и протоколы передачи файлов не засчитывать.",
      "Count file systems of any era and platform: disk (NTFS, ext4, APFS), network (NFS, SMB), cluster and distributed (HDFS, Ceph), for flash memory (F2FS), old (FAT12, HPFS, Files-11) and virtual (procfs, tmpfs). Different versions (ext2, ext3, ext4; FAT16, FAT32) are different answers, and plain FAT counts as FAT32. Operating systems, volume managers, partition schemes and file transfer protocols do not count.",
      GOLDEN_R1),
    P("i23r2", "Назовите видеокарту или графический процессор", "Линейка или модель, как GeForce",
      "Name a graphics card or GPU", "A brand line or model, like GeForce",
      ["видеокарта", "графический процессор", "gpu", "видеочип", "графика"], ["graphics card", "gpu", "graphics processor", "video card", "the", "a"], R2, ROWS2,
      "Засчитывать линейки и модели видеокарт и графических процессоров любой эпохи и производителя: настольные (GeForce, Radeon, RTX 4090), встроенные (Intel UHD), мобильные (Adreno, Mali), профессиональные и вычислительные (Quadro, A100, H100), старые (Voodoo, S3 ViRGE, VGA). Модель и её линейка считаются разными ответами. Процессоры общего назначения, компании без линейки (NVIDIA, AMD) и программные интерфейсы не засчитывать.",
      "Count graphics card and GPU lines and models of any era and maker: desktop (GeForce, Radeon, RTX 4090), integrated (Intel UHD), mobile (Adreno, Mali), professional and compute (Quadro, A100, H100), old (Voodoo, S3 ViRGE, VGA). A model and its line are different answers. General-purpose CPUs, companies without a line (NVIDIA, AMD) and software interfaces do not count.",
      GOLDEN_R2),
    P("i23r3", "Назовите компанию или продукт, в названии которых есть «AI»", "Где AI значит искусственный интеллект, как OpenAI",
      "Name a company or product with \"AI\" in its name", "Where AI means artificial intelligence, like OpenAI",
      ["компания", "продукт", "ai", "ии", "искусственный интеллект", "стартап"], ["company", "product", "ai", "artificial intelligence", "startup", "the", "a"], R3, ROWS3,
      "Засчитывать компании и продукты, в названии которых есть AI как «искусственный интеллект» (OpenAI, Character.AI, Perplexity AI, Meta AI), с точкой или без. Название без суффикса (Mistral вместо Mistral AI) засчитывать. Компании и продукты без AI в названии (ChatGPT, Claude, Gemini, Midjourney) и общие слова не засчитывать.",
      "Count companies and products with AI as \"artificial intelligence\" in the name (OpenAI, Character.AI, Perplexity AI, Meta AI), with or without the dot. A name without the suffix (Mistral for Mistral AI) counts. Companies and products without AI in the name (ChatGPT, Claude, Gemini, Midjourney) and general words do not count.",
      GOLDEN_R3),
    P("i23r4", "Назовите источник открытых данных", "Портал или архив, как Kaggle или data.gov",
      "Name a source of open data", "A portal or archive, like Kaggle or data.gov",
      ["источник данных", "источник", "открытые данные", "портал", "датасет", "данные"], ["data source", "source", "open data", "portal", "dataset", "data", "the", "a"], R4, ROWS4,
      "Засчитывать порталы, архивы и репозитории с открыто доступными данными любой страны и области: государственные (data.gov, Росстат), международные (World Bank, Eurostat), научные (Zenodo, CERN), платформы датасетов (Kaggle, Hugging Face), знаменитые наборы (ImageNet, MNIST, Titanic) и сводные архивы (Common Crawl, Wikipedia dumps). Форматы файлов, базы без открытого доступа, поисковики и общие слова не засчитывать.",
      "Count portals, archives and repositories with openly available data from any country and field: government (data.gov, Rosstat), international (World Bank, Eurostat), scientific (Zenodo, CERN), dataset platforms (Kaggle, Hugging Face), famous datasets (ImageNet, MNIST, Titanic) and bulk archives (Common Crawl, Wikipedia dumps). File formats, databases without open access, search engines and general words do not count.",
      GOLDEN_R4),
    P("i23r5", "Назовите систему контроля версий", "Как Git; любой эпохи",
      "Name a version control system", "Like Git; any era",
      ["система", "система контроля версий", "vcs", "контроль версий", "scm"], ["system", "version control", "version control system", "vcs", "scm", "the", "a"], R5, ROWS5,
      "Засчитывать системы контроля версий любой эпохи: распределённые (Git, Mercurial), централизованные (SVN, CVS, Perforce), древние (SCCS, RCS) и для данных (DVC). Сервисы хостинга репозиториев (GitHub, GitLab, Bitbucket) и общие слова не засчитывать. Оболочки над системой (Git LFS) засчитываются отдельным ответом.",
      "Count version control systems of any era: distributed (Git, Mercurial), centralised (SVN, CVS, Perforce), ancient (SCCS, RCS) and for data (DVC). Repository hosting services (GitHub, GitLab, Bitbucket) and general words do not count. Extensions of a system (Git LFS) count as a separate answer.",
      GOLDEN_R5),
    P("i23r6", "Назовите платформу онлайн-обучения", "Курсы или практика кода, как Coursera",
      "Name an online learning platform", "Courses or coding practice, like Coursera",
      ["платформа", "курсы", "платформа обучения", "онлайн-обучение", "онлайн школа", "сайт"], ["platform", "courses", "learning platform", "online learning", "online school", "site", "website", "the", "a"], R6, ROWS6,
      "Засчитывать платформы онлайн-обучения любой страны и эпохи: курсы (Coursera, Udemy, Stepik), практика кода (LeetCode, Codewars), школы (Skillbox, Яндекс Практикум), университетские (MIT OpenCourseWare, CS50), учебные системы (Moodle) и ранние (PLATO). Видеохостинги, энциклопедии, сайты вопросов и ответов и общие слова не засчитывать.",
      "Count online learning platforms of any country and era: courses (Coursera, Udemy, Stepik), coding practice (LeetCode, Codewars), schools (Skillbox, Yandex Practicum), university (MIT OpenCourseWare, CS50), learning systems (Moodle) and early ones (PLATO). Video hosts, encyclopedias, Q&A sites and general words do not count.",
      GOLDEN_R6),
    P("i23r7", "Назовите слово или название, в котором есть «кибер» (cyber)", "Как cybersecurity; по-английски или по-русски",
      "Name a word or name that contains \"cyber\"", "Like cybersecurity; English or Russian",
      ["слово", "название", "слово с кибер", "кибер"], ["word", "name", "word with cyber", "cyber", "the", "a"], R7, ROWS7,
      "Засчитывать слова, термины, названия компаний, продуктов, игр и персонажей, в которых есть «cyber» или «кибер» (cybersecurity, Cyberpunk, Cybertruck, Cyborg, Киберспорт). Слово «киборг» засчитывать, хотя оно сокращено от cybernetic organism. Одна приставка без слова, слова без «cyber» и «кибер» и общие слова не засчитывать. Одно слово по-русски и по-английски считается одним ответом.",
      "Count words, terms, names of companies, products, games and characters that contain \"cyber\" or \"кибер\" (cybersecurity, Cyberpunk, Cybertruck, Cyborg, Киберспорт). Cyborg counts although it is a shortening of cybernetic organism. The prefix alone, words without cyber and general words do not count. One word in Russian and English is one answer.",
      GOLDEN_R7),
]

write_day(23, rare, OUT, EN_OUT, "gen_it_day23.py")
