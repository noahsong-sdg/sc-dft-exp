# Fresh all-energy band7 response-weight probe using qualified serial QE libraries.
ifndef QE_ROOT
$(error QE_ROOT must identify the isolated configured source tree)
endif
include $(QE_ROOT)/make.inc
RESEARCH := $(abspath $(dir $(lastword $(filter %fine_response_band7.mk,$(MAKEFILE_LIST)))))
MODFLAGS := $(MOD_FLAG). $(BASEMOD_FLAGS) $(foreach d,PW/src dft-d3 LR_Modules PP/src PHonon/PH SCTK/src,$(MOD_FLAG)$(QE_ROOT)/$(d))
FF := $(F90FLAGS) -ffp-contract=off -ffree-line-length-none $(MODFLAGS)
CORELIBS := $(QE_ROOT)/SCTK/src/libsctk.a $(QE_ROOT)/PP/src/libpp.a $(QE_ROOT)/PHonon/PH/libph.a $(QE_ROOT)/LR_Modules/liblrmod.a $(QE_ROOT)/PW/src/libpw.a $(QE_ROOT)/KS_Solvers/libks_solvers.a $(QE_ROOT)/dft-d3/libdftd3qe.a $(BASEMODS) $(QELIBS)
.NOTPARALLEL:
fine-response-band7.x: fine_response_band7.o current_geometry.o nested_velocity_input.o
	$(LD) $(LDFLAGS) -o $@ $^ $(CORELIBS)
nested_velocity_input.o: $(RESEARCH)/nested_velocity_input.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
current_geometry.o: current_geometry.f90 nested_velocity_input.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
fine_response_band7.o: $(RESEARCH)/fine_response_band7.f90 current_geometry.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
