# Explicit2K rank1 nonlinear action; frozen legacy driver is never compiled.
include $(RESEARCH)/portable_gap/full_link.mk

temperature-residual.x: temperature_residual_driver_v2.o temperature_residual_candidate.o temperature_residual_apply.o linear_image_checkpoint.o native_rotation.o slab_operator.o cached_kel.o cached_phonon.o tiled_operator.o tc_native_oracle.o native_coefficients.o streamed_coulomb.o saved_coulomb.o native_state_io.o hash_stream.o hash_pipe.o
	$(LD) $(LDFLAGS) -o $@ $^ $(CORELIBS)
temperature_residual_candidate.o: $(RESEARCH)/temperature_residual_candidate.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
linear_image_checkpoint.o: $(RESEARCH)/portable_gap/linear_image_checkpoint.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
temperature_residual_apply.o: $(RESEARCH)/temperature_residual_apply.f90 linear_image_checkpoint.o tiled_operator.o tc_native_oracle.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
temperature_residual_driver_v2.o: $(RESEARCH)/temperature_residual_driver_v2.f90 temperature_residual_candidate.o temperature_residual_apply.o native_state_io.o saved_coulomb.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
