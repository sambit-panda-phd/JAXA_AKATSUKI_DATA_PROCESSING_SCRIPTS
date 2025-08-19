#!/usr/bin/env python2
# -*- coding: utf-8 -*-
"""
Created on Tue Jan 16 11:47:42 2018

@author: sambit
"""

# Data for Level 2b
import numpy as np 
import matplotlib.pyplot as plt
from astropy.io import fits
from astropy.wcs import WCS
from astropy.wcs import find_all_wcs
from astropy.utils.data import get_pkg_data_filename
from scipy import ndimage
from matplotlib.ticker import FormatStrFormatter
from osgeo import gdal

filename = get_pkg_data_filename('/sachome/sambit/IITP/project_data/vco-v-lir-3-cdr-v1.0/vco-v-lir-3-cdr-v1.0/vcolir_1001/data/r0025/lir_20160825_021605_pic_l2b_v10.fit')
hdu1 = fits.open(filename)
image_data1=hdu1[1].data

plt.imshow(image_data1[60:,100:290],cmap='spectral',origin='lower',vmin=220.0,vmax=245.0)
plt.title('25-08-2016 02:16:05')
plt.xlabel('East Longitude')
plt.ylabel('Latitude')
plt.colorbar()

######for high pass filter
img_hpf =  ndimage.gaussian_laplace(image_data1,sigma=3)
plt.imshow(img_hpf,cmap='copper_r',origin='lower')
plt.colorbar()

hdu_list2 = fits.open('/sachome/sambit/IITP/project_data/vco-v-lir-3-sedr-v1.0/vcolir_2001/geometry/r0025/lir_20160825_021605_pic_geo_v10.fit')
#hdu_list2.info()

lat = hdu_list2[1].data
lon = hdu_list2[2].data
               

#### for gray scale
lat = hdu_list2[1].data[60:,100:290]
lon = hdu_list2[2].data[60:,100:290]

lat = hdu_list2[1].data
lon = hdu_list2[2].data
               
#lon=np.ma.masked_invalid(lon)
#lat=np.ma.masked_invalid(lat)

#lon=lon[120:140,160:180]
#lat=lat[120:140,160:180]

lon1=np.round(lon,decimals=2)
lat1=np.round(lat,decimals=2)

fig,ax=plt.subplots()
im = ax.imshow(img_hpf,cmap='OrRd',origin='lower',vmin=-0.20,vmax=0.05)
#im = ax.imshow(image_data1[120:140,160:180],cmap='gray')
cbar = fig.colorbar(im,ax=ax)
cbar.ax.tick_params(labelsize=11)
cbar.set_label('High-passed Brightness temperature (K)',rotation=270)
a=ax.get_xticks()
aa=ax.get_yticks()
fig.set_dpi(3000)

a1=np.array([np.nanmean(lon1[:,i]) for i in a[:-1]])
a2=np.array([np.nanmean(lat1[i,:]) for i in aa[:-1]])
ax.set_xticklabels(np.round(a1,decimals=2),rotation=0)
ax.set_yticklabels(np.round(a2,decimals=2),rotation=0)
ax.set_title('25-08-2016 02:16:05')
ax.set_xlabel('East Longitude')
ax.set_ylabel('Latitude')
#ax.grid()
fig.savefig('lir_hpf.png')

plt.xlabel('East Longitude')
plt.ylabel('Latitude')


######### Histogram #########
image_data1 = hdu1[1].data
print('Min:', np.min(image_data1))
print('Max:', np.max(image_data1))
print('Mean:', np.mean(image_data1))
print('Stdev:', np.std(image_data1))
print(type(image_data1.flatten()))
NBINS = 1000
histogram = plt.hist(image_data1.flatten(), NBINS)
plt.xlabel('Brightness Temp (K)')
plt.ylabel('Frequency')
plt.title('25-08-2016 02:16:05')



##for background correction
from astropy import units as u
from astropy.analytic_functions import blackbody_lambda, blackbody_nu
from astropy.utils.exceptions import AstropyDeprecationWarning

#wavelengths = [8,9,10,11,12] * u.AA
wavelength = [10*10000] * u.AA
Tb = hdu1[1].header['LI_HD_T']
Tb = (Tb + 273) * u.K
Tb_0 = 230 * u.K

#with np.errstate(all='ignore'):
#     with warnings.catch_warnings():
#          warnings.simplefilter('ignore', AstropyDeprecationWarning)
B_Tb = blackbody_lambda(wavelength, Tb)

B_Tb_0 = blackbody_lambda(wavelength,Tb_0)

Ic = np.empty((248,328))
Cb=1 #To be obtained from the deep spae images or from the Literature
inv = np.NaN
for i in range(248):
    for j in range(328):
        if image_data1[i,j] != inv:
           Ic[i,j] = image_data1[i,j] - Cb*(B_Tb.value - B_Tb_0.value)
           

           
####for opening tiff files and plot contours
filename = "/sachome/sambit/IITP/project_data/Venus_Magellan_Topography_Global_4641m.tif"
#new_file = "/sachome/sambit/IITP/project_data/test.tif"
gdal_data = gdal.Open(filename)
band1 = gdal_data.GetRasterBand(1)
nodataval = band1.GetNoDataValue()

# convert to a numpy array
data_array = gdal_data.ReadAsArray().astype(np.float)

tif_lat = np.arange(-90,90,180.0/248)
tif_lon = np.arange(-180,180,360.0/328)

tif_lat = np.round(tif_lat,decimals=2)
tif_lon = np.round(tif_lon,decimals=2)
#grid =  np.meshgrid(lat,lon)

# replace missing values if necessary
if np.any(data_array == nodataval):
    data_array[data_array == nodataval] = np.nan
#Plot out data with Matplotlib's 'contour'
fig = plt.figure(figsize = (10, 8))
ax = fig.add_subplot(111)



########for thermal disk image
lat = hdu_list2[1].data
lon = hdu_list2[2].data
               
#lon=np.ma.masked_invalid(lon)
#lat=np.ma.masked_invalid(lat)

#lon=lon[120:140,160:180]
#lat=lat[120:140,160:180]

lon1=np.round(lon,decimals=2)
lat1=np.round(lat,decimals=2)

fig,ax=plt.subplots()
im = ax.imshow(img_hpf,cmap='gray',zorder=1)
#im = ax.imshow(image_data1[120:140,160:180],cmap='gray')
cbar = fig.colorbar(im,ax=ax)
cbar.set_label('brightness temperature (K)',rotation=270)
a=ax.get_xticks()
aa=ax.get_yticks()

a1=np.array([np.nanmean(lon1[:,i]) for i in a[:-1]])
a2=np.array([np.nanmean(lat1[i,:]) for i in aa[:-1]])
ax.set_xticklabels(np.round(a1,decimals=2),rotation=0)
ax.set_yticklabels(np.round(a2,decimals=2),rotation=0)
ax.set_xlabel('Longitude')
ax.set_ylabel('Latitude')
ax.grid()

