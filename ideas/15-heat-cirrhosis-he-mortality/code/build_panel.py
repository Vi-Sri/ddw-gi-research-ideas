"""Build state-month panel: CDC WONDER cirrhosis deaths (D76, 1999-2020) x NOAA nClimDiv statewide temps."""
import pandas as pd, numpy as np, re

def parse_wonder_txt(path):
    """Parse the innerText dump of a WONDER results page (State x Year x Month, ICD-10 K70/K73/K74)."""
    s = open(path).read()
    j = s.find('\nState'); k = s.find('Notes:')
    rows = []
    for line in s[j:k].split('\n'):
        m = re.match(r'^([A-Za-z .]+) \((\d+)\)\t(\d{4})\t([A-Za-z]{3})\., (\d{4})\t(\d+|Suppressed)\t', line)
        if m:
            rows.append((m.group(2), int(m.group(3)), m.group(4), m.group(6)))
    df = pd.DataFrame(rows, columns=['state_fips', 'year', 'month_name', 'deaths'])
    mo = {m: i + 1 for i, m in enumerate(['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])}
    df['month'] = df['month_name'].map(mo)
    df['deaths_n'] = pd.to_numeric(df['deaths'], errors='coerce')
    return df

def parse_climdiv_state(path):
    """Parse nClimDiv statewide monthly mean temp file (division code 002 = statewide)."""
    rows = []
    for line in open(path):
        t = line.split()
        code = t[0]
        if len(code) < 10 or code[3:6] != '002':
            continue
        for m in range(1, 13):
            v = float(t[m])
            rows.append((code[:3], int(code[6:10]), m, np.nan if v < -90 else v))
    fipsmap = {'001':'01','002':'04','003':'05','004':'06','005':'08','006':'09','007':'10','008':'12','009':'13','010':'16','011':'17','012':'18','013':'19','014':'20','015':'21','016':'22','017':'23','018':'24','019':'25','020':'26','021':'27','022':'28','023':'29','024':'30','025':'31','026':'32','027':'33','028':'34','029':'35','030':'36','031':'37','032':'38','033':'39','034':'40','035':'41','036':'42','037':'44','038':'45','039':'46','040':'47','041':'48','042':'49','043':'50','044':'51','045':'53','046':'54','047':'55','048':'56','050':'02'}
    cl = pd.DataFrame(rows, columns=['st_code','year','month','tempF'])
    cl['state_fips'] = cl.st_code.map(fipsmap)
    return cl.dropna(subset=['state_fips'])
