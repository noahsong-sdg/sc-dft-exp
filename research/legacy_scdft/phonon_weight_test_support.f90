module kinds
 use iso_fortran_env,only:dp=>real64
end module
module constants
 use kinds
 real(dp),parameter :: pi=acos(-1._dp)
end module
module sctk_val
 use kinds
 integer :: scdft_kernel=2,nmf=10,nci=10
 logical :: zero_kelvin=.false.
 real(dp) :: mf(10),wmf(10,2),emin
end module
