! Copyright (C) 2026 Noah Song. GNU GPL-2.0-or-later.
program phonon_cache_rows_driver
  use kinds,only:dp
  use iso_fortran_env,only:int64
  use selected_field_row,only:baseline=>evaluate_row
  use cached_field_row,only:cached=>evaluate_row
  use phonon_weight_cache
  implicit none
  integer,parameter :: n=67940
  type(weight_cache) :: cache
  real(dp) :: x(n),d(n),gap(n),vc(20,26,512,8),gg(3,6:7,512,8),omega(3,512,8)
  real(dp) :: targets(4),beta,values(3,16,4),elapsed
  integer :: cells(n),bands(n),target_cells(4),u,ios,block,row,point,pass,i
  integer(int64) :: began,ended,rate,hits,misses
  character :: extra
  open(newunit=u,file='partners.bin',status='old',access='stream',form='unformatted')
  read(u) x,d,gap,cells,bands
  read(u,iostat=ios) extra
  if(ios>=0) error stop 'Trailing partners'
  close(u)
  open(newunit=u,file='rows.in',status='old')
  read(u,*) beta;read(u,*) targets;read(u,*) target_cells
  if(beta/=19613.355577892344_dp.or.any(target_cells/=[1,1,1,512])) error stop 'Registered rows'
  close(u)
  open(newunit=u,file='expanded.bin',status='old',access='stream',form='unformatted')
  do block=1,8
    read(u) vc(:,:,:,block),gg(:,:,:,block),omega(:,:,block)
  end do
  read(u,iostat=ios) extra
  if(ios>=0) error stop 'Trailing expansion'
  close(u)
  call initialize_native_field_weights()
  open(newunit=u,file='timings.txt',status='new')
  do pass=1,4
    call clear_weights(cache)
    i=0
    call system_clock(began,rate)
    do block=1,8
      point=mod((block-1)/2,2)+1
      do row=1,4
        if((point==1.and.row==4).or.(point==2.and.row/=4)) cycle
        i=i+1
        if(pass==1.or.pass==4) then
          call baseline(beta,targets(row),x,d,gap,cells,bands,vc(:,:,:,block),gg(:,:,:,block), &
            omega(:,:,block),0._dp,values(1,i,pass),values(2,i,pass),values(3,i,pass))
        else
          call cached(cache,beta,targets(row),x,d,gap,cells,bands,vc(:,:,:,block),gg(:,:,:,block), &
            omega(:,:,block),0._dp,values(1,i,pass),values(2,i,pass),values(3,i,pass))
        end if
      end do
    end do
    call system_clock(ended)
    elapsed=real(ended-began,dp)/real(rate,dp)
    call cache%counts(hits,misses)
    write(u,'(i3,es26.17e3,2i14)') pass,elapsed,hits,misses
    flush(u)
    if(i/=16) error stop 'Incomplete rows'
    if(pass>1) then
      if(any(transfer(values(:,:,pass),[0_int64],48)/=transfer(values(:,:,1),[0_int64],48))) &
        error stop 'Row cache bit mismatch'
    end if
  end do
  close(u)
  open(newunit=u,file='values.bin',status='new',access='stream',form='unformatted')
  write(u) values
  close(u)
  print '(a)', 'PHONON_CACHE_ROWS_BITWISE_PASS; no full-study speedup'
end program
