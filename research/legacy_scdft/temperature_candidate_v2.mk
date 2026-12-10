ifndef QE_ROOT
$(error QE_ROOT must identify the isolated configured source tree)
endif
RESEARCH := $(abspath $(dir $(lastword $(MAKEFILE_LIST))))
include $(QE_ROOT)/make.inc
FF := $(F90FLAGS) -ffp-contract=off -ffree-line-length-none $(MOD_FLAG)$(QE_ROOT)/Modules
.DEFAULT_GOAL := temperature-candidate.x
temperature-candidate.x: reduced_nonlinear_core.o temperature_candidate_driver_v2.o
	$(LD) $(LDFLAGS) -o $@ $^ $(LAPACK_LIBS) $(BLAS_LIBS)
reduced_nonlinear_core.o: $(RESEARCH)/reduced_nonlinear_core.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
temperature_candidate_driver_v2.o: $(RESEARCH)/temperature_candidate_driver_v2.f90 reduced_nonlinear_core.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
