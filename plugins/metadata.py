import webbrowser
from PIL import ExifTags, Image
from PIL.ExifTags import TAGS


def _to_float(val):
    if isinstance(val, tuple):
        return float(val[0]) / float(val[1]) if val[1] else 0.0
    return float(val)


def get_exif(fn):
    try:
        ret = {}
        print('[+]Checking the Metadata...\n')
        with Image.open(fn) as img:
            exif = img.getexif() if hasattr(img, 'getexif') else None
            if not exif:
                print('Metadata is not Much Informative:')
                return -1
            for tag, value in exif.items():
                decoded = TAGS.get(tag, tag)
                ret[decoded] = value
            if hasattr(ExifTags, 'IFD'):
                try:
                    gps_ifd = exif.get_ifd(ExifTags.IFD.GPSInfo)
                    if gps_ifd:
                        ret['GPSInfo'] = gps_ifd
                except Exception:
                    pass
        return ret
    except OSError:
        print('\nERROR : File not found or unsupported image format')
        return -1


def gps_analyzer(img_path):
    a = get_exif(img_path)
    if a == -1:
        return
    for x, y in a.items():
        print('%s : %s' % (x, y))

    gps = a.get('GPSInfo')
    if isinstance(gps, dict) and 2 in gps and 4 in gps:
        lat_vals = [_to_float(v) for v in gps[2]]
        latref = gps.get(1, 'N')
        lon_vals = [_to_float(v) for v in gps[4]]
        lonref = gps.get(3, 'E')

        lat = lat_vals[0] + lat_vals[1] / 60.0 + lat_vals[2] / 3600.0
        lon = lon_vals[0] + lon_vals[1] / 60.0 + lon_vals[2] / 3600.0
        if latref == 'S':
            lat = -lat
        if lonref == 'W':
            lon = -lon
        map_it(lat, lon)
    else:
        print('\nGPS location not found')


def map_it(lat, lon):
    print('')
    print('Accurate Latitude  : %s' % lat)
    print('Accurate Longitude : %s' % lon)
    print('')
    maps_url = 'https://maps.google.com/maps?q=%s,+%s' % (lat, lon)
    openWeb = input('Open GPS location in web broser? (Y/N) ')
    if openWeb.upper() == 'Y':
        webbrowser.open(maps_url, new=2)
