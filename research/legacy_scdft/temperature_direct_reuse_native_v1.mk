# Fresh direct point-basis projection; reference libraries only.
include $(RESEARCH)/portable_gap/operator_compile_reuse_v1.mk

temperature-direct-projection.x: temperature_compact_driver.o temperature_residual_candidate.o full_nonlinear_probe.o reduced_nonlinear_core.o direct_point_input_v1.o direct_projection_v1.o native_rotation.o slab_operator.o cached_kel.o cached_phonon.o tiled_operator.o tc_native_oracle.o native_coefficients.o streamed_coulomb.o saved_coulomb.o native_state_io.o hash_stream.o hash_pipe.o
	$(LD) $(LDFLAGS) -o $@ $^ $(CORELIBS)

native_coefficients.o: $(RESEARCH)/portable_gap/native_coefficients.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
streamed_coulomb.o: $(RESEARCH)/portable_gap/streamed_coulomb.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
saved_coulomb.o: $(RESEARCH)/portable_gap/saved_coulomb.f90 native_coefficients.o streamed_coulomb.o slab_operator.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
native_state_io.o: $(RESEARCH)/portable_gap/native_state_io.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
hash_stream.o hash_pipe.o: %.o: $(RESEARCH)/portable_gap/%.c
	/usr/bin/clang -O2 -Wall -Wextra -c $< -o $@

temperature_residual_candidate.o: $(RESEARCH)/temperature_residual_candidate.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
reduced_nonlinear_core.o: $(RESEARCH)/reduced_nonlinear_core.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
direct_point_input_v1.o: $(RESEARCH)/direct_point_input_v1.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
direct_projection_v1.o: $(RESEARCH)/direct_projection_reuse_v1.f90
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
full_nonlinear_probe.o: $(RESEARCH)/direct_projection_native_pass_v1.f90 reduced_nonlinear_core.o direct_point_input_v1.o direct_projection_v1.o tiled_operator.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
temperature_compact_driver.o: $(RESEARCH)/temperature_compact_driver.f90 temperature_residual_candidate.o full_nonlinear_probe.o native_state_io.o saved_coulomb.o
	$(MPIF90) $(FF) -fcheck=all -c $< -o $@
