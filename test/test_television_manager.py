from unittest import TestCase

from manager.television_manager import TelevisionManager
from model.television import Television


class Test(TestCase):
   def setUp(self):
       self.television = Television()
       self.television_control = TelevisionManager(self.television)

   def test_television_power(self):
       self.television_control.power_on()
       self.assertTrue(self.television.get_power())

   def test_television_power_off_after_default_off(self):
       self.television_control.power_on()
       self.television_control.power_off()
       self.television_control.power_on()
       self.assertTrue(self.television.get_power())


   def test_television_change_channel(self):
       self.television_control.power_on()
       self.assertTrue(self.television.get_power())
       self.television_control.next_channel()

   def test_television_next_channel(self):
       self.television_control.power_on()
       self.assertTrue(self.television.get_power())
       self.television_control.next_channel()
       self.assertEqual(2, self.television.get_channel())

   def test_television_previous_channel(self):
       self.television_control.power_on()
       self.assertTrue(self.television.get_power())
       self.television_control.next_channel()
       self.television_control.next_channel()
       self.television_control.previous_channel()
       self.assertEqual(2, self.television.get_channel())

   def test_channel_cannot_be_zero(self):
       self.television_control.power_on()
       self.assertTrue(self.television.get_power())
       self.television_control.next_channel()
       self.television_control.previous_channel()
       self.television_control.previous_channel()
       self.television_control.previous_channel()
       self.assertEqual(1, self.television.get_channel())

   def test_increase_in_volume_when_power_not_on(self):
       self.television_control.volume_up()
       self.assertEqual(0, self.television.get_volume())
       self.television_control.power_on()
       self.television_control.volume_up()
       self.television_control.volume_up()
       self.assertEqual(2, self.television.get_volume())

   def test_decrease_in_volume_when_power_off(self):
       self.television_control.volume_down()
       self.assertEqual(0, self.television.get_volume())
       self.television_control.power_on()
       self.television_control.volume_up()
       self.television_control.volume_down()
       self.assertEqual(0, self.television.get_volume())

   def test_volume_down_cannot_be_less_than_zero(self):
       self.television_control.power_on()
       self.television_control.volume_up()
       self.television_control.volume_down()
       self.television_control.volume_down()
       self.assertEqual(0, self.television.get_volume())

   def test_channel_cannot_be_greater_than_10(self):
        self.television_control.power_on()
        for _ in range(13):
            self.television_control.next_channel()
        self.assertEqual(10, self.television.get_channel())

   def test_set_channel_cannot_be_more_than_10_and_less_than_zero(self):
       self.television_control.power_on()
       self.television_control.set_channel(15)
       self.assertEqual(10, self.television.get_channel())
       self.television_control.set_channel(-1)
       self.assertEqual(1, self.television.get_channel())




