from typing import List
import re


class Solution:
    def validateCoupons(self, code: List[str], businessLine: List[str], isActive: List[bool]) -> List[str]:
        def is_valid_code(code):
            return re.match( r'^[a-zA-Z0-9_]+$', code)

        def is_valid_business_line(business_line):
            return business_line in {"electronics", "grocery", "pharmacy", "restaurant"}

        coupons = list(zip(businessLine, code, isActive))
        valid_coupons = [coupon for coupon in coupons if coupon[2] and is_valid_code(coupon[1]) and is_valid_business_line(coupon[0])]
        valid_coupons.sort()
        return [coupon[1] for coupon in valid_coupons]


solution = Solution()
assert solution.validateCoupons(["SAVE20","","PHARMA5","SAVE@20"], businessLine = ["restaurant","grocery","pharmacy","restaurant"], isActive = [True,True,True,True]) == ["PHARMA5","SAVE20"]
assert solution.validateCoupons(["GROCERY15","ELECTRONICS_50","DISCOUNT10"], businessLine = ["grocery","electronics","invalid"], isActive = [False,True,True]) == ["ELECTRONICS_50"]

