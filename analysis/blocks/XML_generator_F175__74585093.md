# XML_generator_F175

Source: `74585093-2802-4F03-8B68-1F2089AAB081.tbx`

- `MainLibrary.Serial` **XML_generator_F175**
  - `MainLibrary.ExecFile` **ExecFile**
    - file: `P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari\Signal_Mapping.py`
  - `MainLibrary.Exec` **XML_generator**
    - python:
      ```python
      import os
      import xml.etree.cElementTree as ET
      import xml.dom.minidom
      
      #define xml; file name and path where it exists
      path = 'P:\Ferrari\AuD_Work_Folder_Ferrari\HiL_Mapping_Files_Ferrari'
      xml_path = path+"\FILE.xml"
      
      #xml generation
      m_encoding = 'UTF-8'
      xsd = {'xmlns:xsd':'http://www.w3.org/2001/XMLSchema','xmlns:xsi':"http://www.w3.org/2001/XMLSchema-instance",'xmlns':"http://www.asam.net/XILAPI/Mapping/1.0"}
      
      
      root = ET.Element("Mapping",xsd)
      FWLabelList = ET.SubElement(root, "FrameworkLabelList")
      TBLabelList = ET.SubElement(root, "TestbenchLabelList",PortId="")
      MTable = ET.SubElement(root, "MappingTable")
      RMList = ET.SubElement(MTable, "RasterMappingList")
      LMList = ET.SubElement(MTable,"LabelMappingList")
      ET.SubElement(RMList,"RasterMapping",PortId="",FrameworkRasterName="",TestbenchRasterName="")
      SMList = ET.SubElement(MTable,"StringMappingList")
      SMGroup = ET.SubElement(SMList,"StringMappingGroup",PortId="")
      ET.SubElement(SMGroup,"StringMapping",FrameworkString="",TestbenchString="")
      
      for key in Signal_Mapping.keys():
      
          #for FrameworkLabelList
          dict1 = {"Id":key,"Type":"StringVariable"}
          FWLabel=ET.SubElement(FWLabelList, "FrameworkLabel",dict1)
          ET.SubElement(FWLabel, "CustomProperties")
      
          #for TestbenchLabelList
          signal_path= Signal_Mapping[key]
          TBLabel = ET.SubElement(TBLabelList, "TestbenchLabel",Id=signal_path)
          ET.SubElement(TBLabel,"TestbenchSimpleType",Type="StringValue")
      
          #for mapping table    
          LM = ET.SubElement(LMList,"LabelMapping")
          dict2 = {"LabelId":signal_path,"PortId":""}
          TBLabelRef = ET.SubElement(LM,"TestbenchLabelReference",dict2)
          FromSim = ET.SubElement(TBLabelRef,"FromSimple")
          ET.SubElement(FromSim,"OneToOne")
          dict3={"LabelId":key}
          ET.SubElement(LM,"FrameworkLabelReference",dict3)
      
      
      
      
      dom = xml.dom.minidom.parseString(ET.tostring(root))
      xml_string = dom.toprettyxml()
      part1, part2 = xml_string.split('?>')
      
      if not os.path.isfile(xml_path):
          filepath = os.path.join(path,"FILE.xml")
      else:
          filepath = xml_path
          
      xfile = open(filepath, 'w')
      
      ##with open("FILE.xml", 'w') as xfile:
      xfile.write(part1 + 'encoding=\"{}\"?>\n'.format(m_encoding) + part2)
      xfile.close()
      print ('xml generation completed')
      
      _AD_.Mapping.Import(xml_path)
      
      print ('XIL mapping element updated')
      ```
