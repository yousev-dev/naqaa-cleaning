# -*- coding: utf-8 -*-
import sys, os
sys.path.insert(0, '/workspace/naqaa-site/pg')
import kit as S
import s_services_a as A, s_services_b as B, s_services_c as C

MAP = {
 'sofa-carpet-cleaning': (A.FAQS, 'أسئلة عن غسيل الكنب والسجاد', 'كل ما يُسأل قبل حجز غسيل كنب أو سجاد في الرياض.'),
 'water-tanks-pools': (A.FAQS if False else __import__('s_services_a').build_tanks and None, '', ''),
}
