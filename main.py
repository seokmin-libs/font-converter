from pathlib import Path
from fontTools.ttLib import TTFont

def convert_otf_to_woff2(folder_path: str):
    folder = Path(folder_path)
    if not folder.exists():
        print(f"폴더가 존재하지 않습니다: {folder}")
        return

    # 폴더 내 모든 .otf 파일 탐색
    otf_files = list(folder.glob("*.otf"))
    if not otf_files:
        print("변환할 OTF 파일이 없습니다.")
        return

    for otf_file in otf_files:
        woff2_file = otf_file.with_suffix(".woff2")
        try:
            # fontTools를 사용하여 OTF를 WOFF2로 변환
            font = TTFont(str(otf_file))
            font.flavor = 'woff2'
            font.save(str(woff2_file))
            font.close()
            print(f"변환 완료: {otf_file.name} -> {woff2_file.name}")
        except Exception as e:
            print(f"변환 실패: {otf_file.name}, {e}")

# 사용 예시
convert_otf_to_woff2("font")
