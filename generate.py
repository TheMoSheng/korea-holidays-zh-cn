import json, re, urllib.request, datetime, pathlib
MAP = json.loads("{\"1월 1일\":\"元旦\",\"설날 전날\":\"春节假期（除夕）\",\"설날\":\"春节\",\"설날 다음 날\":\"春节假期（正月初二）\",\"3ㆍ1절\":\"三一节\",\"어린이날\":\"儿童节\",\"부처님 오신 날\":\"佛诞日\",\"현충일\":\"显忠日\",\"전국동시지방선거\":\"地方选举日\",\"광복절\":\"光复节\",\"추석 전날\":\"中秋节假期（前一天）\",\"추석\":\"中秋节\",\"추석 다음 날\":\"中秋节假期（后一天）\",\"개천절\":\"开天节\",\"한글날\":\"韩文日\",\"기독탄신일\":\"圣诞节\",\"임시공휴일\":\"临时公共假日\",\"제21대 국회의원선거\":\"第21届国会议员选举日\",\"제22대국회의원선거\":\"第22届国会议员选举日\",\"대통령선거\":\"总统选举日\",\"노동절\":\"劳动节\",\"제헌절\":\"制宪节\",\"임시공휴일(대통령선거)\":\"总统选举日（临时公共假日）\"}")
MAP["3·1절"] = MAP["3ㆍ1절"]
MAP["제22대 국회의원선거"] = MAP["제22대국회의원선거"]
def translate(s):
    if s in MAP: return MAP[s]
    m = re.fullmatch(r'대체공휴일\((.+)\)', s)
    if m: return translate(m[1]) + '（补休）'
    raise ValueError('Unreviewed holiday: ' + s)
def main():
    url = 'https://raw.githubusercontent.com/hyunbinseo/holidays-kr/main/public/basic.json'
    with urllib.request.urlopen(url, timeout=30) as response:
        data = json.load(response)
    lines = json.loads("[\"BEGIN:VCALENDAR\",\"VERSION:2.0\",\"PRODID:-//Korea Holidays ZH CN//Calendar//ZH-CN\",\"CALSCALE:GREGORIAN\",\"X-WR-CALNAME:韩国法定节假日\",\"X-WR-TIMEZONE:Asia/Seoul\",\"REFRESH-INTERVAL;VALUE=DURATION:P1D\"]")
    if len(data) < 10: raise ValueError('Incomplete upstream data')
    for year, days in sorted(data.items()):
        for day, names in sorted(days.items()):
            d = datetime.date.fromisoformat(day)
            assert str(d.year) == year and isinstance(names, list) and names
            for i, name in enumerate(names):
                lines += ['BEGIN:VEVENT',f'UID:{day}-{i}@korea-holidays-zh-cn','DTSTAMP:20261203T000000Z',f'DTSTART;VALUE=DATE:{d:%Y%m%d}',f'DTEND;VALUE=DATE:{d+datetime.timedelta(days=1):%Y%m%d}','SUMMARY:'+translate(name),'TRANSP:TRANSPARENT','END:VEVENT']
    lines += ['END:VCALENDAR']
    pathlib.Path('holidays.ics').write_bytes(('\r\n'.join(lines)+'\r\n').encode('utf-8'))
if __name__ == '__main__': main()
