from astropy.utils import iers

iers.conf.auto_download = False     # never download: work offline
iers.conf.auto_max_age = 60         # accept a table up to 60 days old
