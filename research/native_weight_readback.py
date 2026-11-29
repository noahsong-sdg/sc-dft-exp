"""Compare actual emitted native weights to independently justified intervals.

No context/provenance owner here: callers must bind state/order/beta/counts,
interval producer, native executable and terminal receipt before adoption.
"""
import array
from fractions import Fraction as F
from block_factor_readback import vector
from block_frobenius_enclosure import outward


def check(native_path, interval_path, count):
    if not isinstance(count,int) or isinstance(count,bool) or count<1:
        raise ValueError('Positive native weight count required')
    values=vector(native_path,count);pairs=vector(interval_path,2*count)
    errors=array.array('d');largest=F(0);relative=F(0);outside=0;zero_lower=0
    for j,value in enumerate(values):
        low,high=pairs[2*j:2*j+2]
        if value<0 or low<0 or low>high:
            raise ValueError('Ordered nonnegative weight intervals and native values required')
        error=max(abs(F(value)-F(low)),abs(F(value)-F(high)))
        errors.append(outward(error,True));largest=max(largest,error)
        outside+=not low<=value<=high
        if low>0:relative=max(relative,error/F(low))
        else:zero_lower+=1
    return errors,dict(all_native_weights_compared=count,
        native_points_outside_reference_intervals=outside,
        maximum_absolute_error_upper=outward(largest,True),
        maximum_relative_error_upper=None if zero_lower else outward(relative,True),
        reference_zero_lower_count=zero_lower,interval_provenance_required=True,
        kernel_error_enclosed=False,physical_response_verified=False)
