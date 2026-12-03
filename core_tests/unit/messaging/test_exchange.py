"""
Created on 15 Nov 2025

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/messaging/test_exchange.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
https://stackoverflow.com/questions/8047736/how-to-load-data-from-a-file-for-a-unit-test-in-python
"""

import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.messaging.exchange import Exchange
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestExchange(MRCSTestCase):
    __jdict1 = None
    __jdict2 = None


    @classmethod
    def setUpClass(cls):
        cls.__jdict1 = cls.load_json('rabbitmq_exchange1.json')
        cls.__jdict2 = cls.load_json('rabbitmq_exchange2.json')


    def test_construct_from_jdict(self):
        obj1 = Exchange.construct_from_jdict(self.__jdict1)
        self.assertEqual('Exchange:{name:topic_log, exchange_type:topic, durable:False, internal:False, '
                         'auto_delete:False, message_stats:MessageStats:{publish_in:7, publish_out:10}}', str(obj1))


    def test_construct_from_none(self):
        obj1 = Exchange.construct_from_jdict(None)
        self.assertEqual(None, obj1)


    def test_eq(self):
        obj1 = Exchange.construct_from_jdict(self.__jdict1)
        obj2 = Exchange.construct_from_jdict(self.__jdict1)
        self.assertEqual(True, obj1 == obj2)


    def test_neq(self):
        obj1 = Exchange.construct_from_jdict(self.__jdict1)
        obj2 = Exchange.construct_from_jdict(self.__jdict2)
        self.assertEqual(False, obj1 == obj2)


    def test_lt(self):
        obj1 = Exchange.construct_from_jdict(self.__jdict1)
        obj2 = Exchange.construct_from_jdict(self.__jdict2)
        self.assertEqual(True, obj1 < obj2)


    def test_nlt(self):
        obj1 = Exchange.construct_from_jdict(self.__jdict2)
        obj2 = Exchange.construct_from_jdict(self.__jdict1)
        self.assertEqual(False, obj1 < obj2)


    def test_as_json(self):
        obj1 = Exchange.construct_from_jdict(self.__jdict1)
        self.assertEqual('{"name": "topic_log", "type": "topic", "durable": false, "internal": false, '
                         '"auto_delete": false, "message_stats": {"publish_in": 7, "publish_out": 10}}',
                         JSONify.dumps(obj1))


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
