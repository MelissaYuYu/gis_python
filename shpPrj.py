# -*- coding: utf-8 -*-
"""
@Time ： 2023/8/22 17:59
@Auth ： RS迷途小书童
@File ：Vector Data Projection Transform.py
@IDE ：PyCharm
@Purpose ：矢量数据投影转换/坐标转换
"""
from osgeo import gdal, ogr, osr


def Projection_Transform(shape_path, save_path, epsg):
    ogr.RegisterAll()
    # 注册所有驱动
    gdal.SetConfigOption("SHAPE_ENCODING", "UTF-8")
    # 定义编码类型为UTF8，防止字段乱码
    ds = ogr.Open(shape_path)
    layer = ds.GetLayer()
    # 打开需要转换的矢量数据，获取图层
    src_proj = layer.GetSpatialRef()
    # 获取其源坐标信息
    layer_name = layer.GetName()
    # 获取图层名称
    ds.Destroy()
    dst_proj = osr.SpatialReference()
    dst_proj.ImportFromEPSG(epsg)
    # 定义目标投影的空间信息
    options = gdal.VectorTranslateOptions(
        format="ESRI Shapefile",
        # 输出格式
        accessMode=None,
        srcSRS=src_proj,
        # 源坐标系
        dstSRS=dst_proj,
        # 目标坐标系
        reproject=True,
        selectFields=None,
        # 保留全部字段
        layerName=layer_name,
        # 图层名称
        geometryType="POLYGON",
        # 数据类型
        dim="XY"
    )
    gdal.VectorTranslate(save_path, srcDS=shape_path, options=options)


# if __name__ == "__main__":
#     in_path = "B:/Personal/九段西.shp"
#     out_path = "B:/Personal/九段西1.shp"
#     in_path.replace("/", "\\")
#     Projection_Transform(in_path, out_path, epsg=4550)
    # 输入文件，输出文件，目标坐标系
