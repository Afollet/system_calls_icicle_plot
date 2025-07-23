import pandas as pd
import os

os.makedirs('data', exist_ok=True)

unix_calls_data = [
    # Root level (Layer 0)
    {'id': 'root', 'parent': '', 'value': 50000, 'label': 'root'},
    
    # Layer 1 - Minimal branches
    {'id': 'unix_syscall', 'parent': 'root', 'value': 30000, 'label': 'unix_sys_syscall'},
    {'id': 'unix_kernel', 'parent': 'root', 'value': 18000, 'label': 'unix_kernel'},
    
    # Layer 2 - Few branches
    {'id': 'genunix_syscall_layer', 'parent': 'unix_syscall', 'value': 20000, 'label': 'genunix_syscall_layer'},
    {'id': 'unix_trap_layer', 'parent': 'unix_syscall', 'value': 8000, 'label': 'unix_trap_layer'},
    
    {'id': 'unix_vm_layer', 'parent': 'unix_kernel', 'value': 12000, 'label': 'unix_vm_layer'},
    {'id': 'unix_io_layer', 'parent': 'unix_kernel', 'value': 5000, 'label': 'unix_io_layer'},
    
    # Layer 3 - Limited branches
    {'id': 'genunix_file_ops', 'parent': 'genunix_syscall_layer', 'value': 12000, 'label': 'genunix_file_ops'},
    {'id': 'genunix_memory_ops', 'parent': 'genunix_syscall_layer', 'value': 6500, 'label': 'genunix_memory_ops'},
    
    {'id': 'unix_page_management', 'parent': 'unix_vm_layer', 'value': 8000, 'label': 'unix_page_management'},
    {'id': 'unix_memory_allocation', 'parent': 'unix_vm_layer', 'value': 3500, 'label': 'unix_memory_allocation'},
    
    # Layer 4 - Controlled branching
    {'id': 'genunix_open_subsystem', 'parent': 'genunix_file_ops', 'value': 7000, 'label': 'genunix_open_subsystem'},
    {'id': 'genunix_rw_subsystem', 'parent': 'genunix_file_ops', 'value': 4500, 'label': 'genunix_rw_subsystem'},
    
    {'id': 'genunix_mmap_subsystem', 'parent': 'genunix_memory_ops', 'value': 4000, 'label': 'genunix_mmap_subsystem'},
    {'id': 'genunix_brk_subsystem', 'parent': 'genunix_memory_ops', 'value': 2000, 'label': 'genunix_brk_subsystem'},
    
    {'id': 'unix_page_fault_handler', 'parent': 'unix_page_management', 'value': 5000, 'label': 'unix_page_fault_handler'},
    {'id': 'unix_tlb_management', 'parent': 'unix_page_management', 'value': 2500, 'label': 'unix_tlb_management'},
    
    # Layer 5 - Final controlled layer
    {'id': 'genunix_vnode_operations', 'parent': 'genunix_open_subsystem', 'value': 4500, 'label': 'genunix_vnode_operations'},
    {'id': 'genunix_file_descriptor_mgmt', 'parent': 'genunix_open_subsystem', 'value': 2000, 'label': 'genunix_file_descriptor_mgmt'},
    
    {'id': 'genunix_read_operations', 'parent': 'genunix_rw_subsystem', 'value': 2500, 'label': 'genunix_read_operations'},
    {'id': 'genunix_write_operations', 'parent': 'genunix_rw_subsystem', 'value': 1800, 'label': 'genunix_write_operations'},
    
    {'id': 'genunix_address_space_mgmt', 'parent': 'genunix_mmap_subsystem', 'value': 2500, 'label': 'genunix_address_space_mgmt'},
    {'id': 'genunix_segment_operations', 'parent': 'genunix_mmap_subsystem', 'value': 1200, 'label': 'genunix_segment_operations'},
    
    {'id': 'unix_vm_fault_core', 'parent': 'unix_page_fault_handler', 'value': 3000, 'label': 'unix_vm_fault_core'},
    {'id': 'unix_anon_page_handler', 'parent': 'unix_page_fault_handler', 'value': 1800, 'label': 'unix_anon_page_handler'},
    
    # Layer 6 - Start expanding branches
    {'id': 'genunix_vn_openat', 'parent': 'genunix_vnode_operations', 'value': 1800, 'label': 'genunix_vn_openat'},
    {'id': 'genunix_vop_lookup', 'parent': 'genunix_vnode_operations', 'value': 1500, 'label': 'genunix_vop_lookup'},
    {'id': 'genunix_vn_rele', 'parent': 'genunix_vnode_operations', 'value': 1000, 'label': 'genunix_vn_rele'},
    
    {'id': 'genunix_falloc', 'parent': 'genunix_file_descriptor_mgmt', 'value': 1200, 'label': 'genunix_falloc'},
    {'id': 'genunix_unfalloc', 'parent': 'genunix_file_descriptor_mgmt', 'value': 600, 'label': 'genunix_unfalloc'},
    
    {'id': 'genunix_vn_read', 'parent': 'genunix_read_operations', 'value': 1500, 'label': 'genunix_vn_read'},
    {'id': 'genunix_uio_read', 'parent': 'genunix_read_operations', 'value': 800, 'label': 'genunix_uio_read'},
    
    {'id': 'genunix_vn_write', 'parent': 'genunix_write_operations', 'value': 1100, 'label': 'genunix_vn_write'},
    {'id': 'genunix_uio_write', 'parent': 'genunix_write_operations', 'value': 600, 'label': 'genunix_uio_write'},
    
    {'id': 'genunix_as_map', 'parent': 'genunix_address_space_mgmt', 'value': 1500, 'label': 'genunix_as_map'},
    {'id': 'genunix_as_unmap', 'parent': 'genunix_address_space_mgmt', 'value': 800, 'label': 'genunix_as_unmap'},
    
    {'id': 'genunix_segvn_create', 'parent': 'genunix_segment_operations', 'value': 700, 'label': 'genunix_segvn_create'},
    {'id': 'genunix_seg_attach', 'parent': 'genunix_segment_operations', 'value': 400, 'label': 'genunix_seg_attach'},
    
    {'id': 'unix_vm_anon_alloc', 'parent': 'unix_vm_fault_core', 'value': 1800, 'label': 'unix_vm_anon_alloc'},
    {'id': 'unix_vm_page_alloc', 'parent': 'unix_vm_fault_core', 'value': 1000, 'label': 'unix_vm_page_alloc'},
    
    {'id': 'unix_anon_getpage', 'parent': 'unix_anon_page_handler', 'value': 1100, 'label': 'unix_anon_getpage'},
    {'id': 'unix_anon_map', 'parent': 'unix_anon_page_handler', 'value': 600, 'label': 'unix_anon_map'},
    
    # Layer 7 - More branches
    {'id': 'genunix_lookuppn', 'parent': 'genunix_vn_openat', 'value': 900, 'label': 'genunix_lookuppn'},
    {'id': 'genunix_vop_open', 'parent': 'genunix_vn_openat', 'value': 700, 'label': 'genunix_vop_open'},
    {'id': 'genunix_audit_openat', 'parent': 'genunix_vn_openat', 'value': 150, 'label': 'genunix_audit_openat'},
    
    {'id': 'genunix_pn_getcomponent', 'parent': 'genunix_lookuppn', 'value': 500, 'label': 'genunix_pn_getcomponent'},
    {'id': 'genunix_dnlc_lookup', 'parent': 'genunix_lookuppn', 'value': 350, 'label': 'genunix_dnlc_lookup'},
    
    {'id': 'ufs_open', 'parent': 'genunix_vop_open', 'value': 400, 'label': 'ufs_open'},
    {'id': 'tmpfs_open', 'parent': 'genunix_vop_open', 'value': 250, 'label': 'tmpfs_open'},
    
    {'id': 'genunix_getf', 'parent': 'genunix_falloc', 'value': 700, 'label': 'genunix_getf'},
    {'id': 'genunix_setf', 'parent': 'genunix_falloc', 'value': 400, 'label': 'genunix_setf'},
    
    {'id': 'genunix_vop_read', 'parent': 'genunix_vn_read', 'value': 900, 'label': 'genunix_vop_read'},
    {'id': 'genunix_rwlock_enter', 'parent': 'genunix_vn_read', 'value': 500, 'label': 'genunix_rwlock_enter'},
    
    {'id': 'genunix_vop_write', 'parent': 'genunix_vn_write', 'value': 650, 'label': 'genunix_vop_write'},
    {'id': 'genunix_rwlock_exit', 'parent': 'genunix_vn_write', 'value': 380, 'label': 'genunix_rwlock_exit'},
    
    {'id': 'genunix_hat_memload', 'parent': 'genunix_as_map', 'value': 900, 'label': 'genunix_hat_memload'},
    {'id': 'genunix_seg_create', 'parent': 'genunix_as_map', 'value': 500, 'label': 'genunix_seg_create'},
    
    {'id': 'unix_anon_alloc', 'parent': 'unix_vm_anon_alloc', 'value': 1100, 'label': 'unix_anon_alloc'},
    {'id': 'unix_swap_alloc', 'parent': 'unix_vm_anon_alloc', 'value': 600, 'label': 'unix_swap_alloc'},
    
    {'id': 'unix_page_create', 'parent': 'unix_vm_page_alloc', 'value': 600, 'label': 'unix_page_create'},
    {'id': 'unix_page_get', 'parent': 'unix_vm_page_alloc', 'value': 350, 'label': 'unix_page_get'},
    
    # Layer 8 - Even more branches
    {'id': 'genunix_strcmp', 'parent': 'genunix_pn_getcomponent', 'value': 300, 'label': 'genunix_strcmp'},
    {'id': 'genunix_pn_skipslash', 'parent': 'genunix_pn_getcomponent', 'value': 150, 'label': 'genunix_pn_skipslash'},
    
    {'id': 'genunix_hash_lookup', 'parent': 'genunix_dnlc_lookup', 'value': 200, 'label': 'genunix_hash_lookup'},
    {'id': 'genunix_dnlc_enter', 'parent': 'genunix_dnlc_lookup', 'value': 120, 'label': 'genunix_dnlc_enter'},
    
    {'id': 'ufs_iget', 'parent': 'ufs_open', 'value': 250, 'label': 'ufs_iget'},
    {'id': 'ufs_access', 'parent': 'ufs_open', 'value': 120, 'label': 'ufs_access'},
    
    {'id': 'tmpfs_lookup', 'parent': 'tmpfs_open', 'value': 150, 'label': 'tmpfs_lookup'},
    {'id': 'tmpfs_create', 'parent': 'tmpfs_open', 'value': 80, 'label': 'tmpfs_create'},
    
    {'id': 'genunix_fd_find', 'parent': 'genunix_getf', 'value': 400, 'label': 'genunix_fd_find'},
    {'id': 'genunix_fd_reserve', 'parent': 'genunix_getf', 'value': 250, 'label': 'genunix_fd_reserve'},
    
    {'id': 'ufs_read', 'parent': 'genunix_vop_read', 'value': 500, 'label': 'ufs_read'},
    {'id': 'tmpfs_read', 'parent': 'genunix_vop_read', 'value': 350, 'label': 'tmpfs_read'},
    
    {'id': 'ufs_write', 'parent': 'genunix_vop_write', 'value': 400, 'label': 'ufs_write'},
    {'id': 'tmpfs_write', 'parent': 'genunix_vop_write', 'value': 200, 'label': 'tmpfs_write'},
    
    {'id': 'genunix_hat_devload', 'parent': 'genunix_hat_memload', 'value': 550, 'label': 'genunix_hat_devload'},
    {'id': 'genunix_hat_load', 'parent': 'genunix_hat_memload', 'value': 300, 'label': 'genunix_hat_load'},
    
    {'id': 'unix_kmem_alloc', 'parent': 'unix_anon_alloc', 'value': 650, 'label': 'unix_kmem_alloc'},
    {'id': 'unix_anon_init', 'parent': 'unix_anon_alloc', 'value': 400, 'label': 'unix_anon_init'},
    
    {'id': 'unix_page_add', 'parent': 'unix_page_create', 'value': 350, 'label': 'unix_page_add'},
    {'id': 'unix_page_sub', 'parent': 'unix_page_create', 'value': 200, 'label': 'unix_page_sub'},
    
    # Layer 9 - Many branches
    {'id': 'genunix_bcmp', 'parent': 'genunix_strcmp', 'value': 180, 'label': 'genunix_bcmp'},
    {'id': 'genunix_strlen', 'parent': 'genunix_strcmp', 'value': 100, 'label': 'genunix_strlen'},
    
    {'id': 'genunix_mod_hash_find', 'parent': 'genunix_hash_lookup', 'value': 120, 'label': 'genunix_mod_hash_find'},
    {'id': 'genunix_hash_destroy', 'parent': 'genunix_hash_lookup', 'value': 70, 'label': 'genunix_hash_destroy'},
    
    {'id': 'ufs_iread', 'parent': 'ufs_iget', 'value': 150, 'label': 'ufs_iread'},
    {'id': 'ufs_ihash', 'parent': 'ufs_iget', 'value': 80, 'label': 'ufs_ihash'},
    
    {'id': 'ufs_getpage', 'parent': 'ufs_read', 'value': 300, 'label': 'ufs_getpage'},
    {'id': 'ufs_ioctl', 'parent': 'ufs_read', 'value': 150, 'label': 'ufs_ioctl'},
    
    {'id': 'tmpfs_getpage', 'parent': 'tmpfs_read', 'value': 200, 'label': 'tmpfs_getpage'},
    {'id': 'tmpfs_map', 'parent': 'tmpfs_read', 'value': 120, 'label': 'tmpfs_map'},
    
    {'id': 'ufs_putpage', 'parent': 'ufs_write', 'value': 250, 'label': 'ufs_putpage'},
    {'id': 'ufs_sync', 'parent': 'ufs_write', 'value': 120, 'label': 'ufs_sync'},
    
    {'id': 'genunix_mmu_probe', 'parent': 'genunix_hat_devload', 'value': 350, 'label': 'genunix_mmu_probe'},
    {'id': 'genunix_hat_update', 'parent': 'genunix_hat_devload', 'value': 180, 'label': 'genunix_hat_update'},
    
    {'id': 'unix_vmem_alloc', 'parent': 'unix_kmem_alloc', 'value': 400, 'label': 'unix_vmem_alloc'},
    {'id': 'unix_vmem_free', 'parent': 'unix_kmem_alloc', 'value': 200, 'label': 'unix_vmem_free'},
    
    {'id': 'unix_page_hashin', 'parent': 'unix_page_add', 'value': 200, 'label': 'unix_page_hashin'},
    {'id': 'unix_page_hashout', 'parent': 'unix_page_add', 'value': 120, 'label': 'unix_page_hashout'},
    
    # Layer 10 - Final layer with purple transition
    {'id': 'genunix_bcopy', 'parent': 'genunix_bcmp', 'value': 100, 'label': 'genunix_bcopy'},
    {'id': 'genunix_bzero', 'parent': 'genunix_bcmp', 'value': 60, 'label': 'genunix_bzero'},
    
    {'id': 'genunix_copyin', 'parent': 'genunix_strlen', 'value': 60, 'label': 'genunix_copyin'},
    {'id': 'genunix_copyout', 'parent': 'genunix_strlen', 'value': 30, 'label': 'genunix_copyout'},
    
    {'id': 'genunix_hash_search', 'parent': 'genunix_mod_hash_find', 'value': 80, 'label': 'genunix_hash_search'},
    {'id': 'genunix_hash_insert', 'parent': 'genunix_mod_hash_find', 'value': 30, 'label': 'genunix_hash_insert'},
    
    {'id': 'ufs_bread', 'parent': 'ufs_getpage', 'value': 180, 'label': 'ufs_bread'},
    {'id': 'ufs_bmap', 'parent': 'ufs_getpage', 'value': 100, 'label': 'ufs_bmap'},
    
    {'id': 'tmpfs_bread', 'parent': 'tmpfs_getpage', 'value': 120, 'label': 'tmpfs_bread'},
    {'id': 'tmpfs_bmap', 'parent': 'tmpfs_getpage', 'value': 60, 'label': 'tmpfs_bmap'},
    
    {'id': 'ufs_bwrite', 'parent': 'ufs_putpage', 'value': 150, 'label': 'ufs_bwrite'},
    {'id': 'ufs_bdwrite', 'parent': 'ufs_putpage', 'value': 80, 'label': 'ufs_bdwrite'},
    
    {'id': 'genunix_btop', 'parent': 'genunix_mmu_probe', 'value': 200, 'label': 'genunix_btop'},
    {'id': 'genunix_ptob', 'parent': 'genunix_mmu_probe', 'value': 120, 'label': 'genunix_ptob'},
    
    {'id': 'unix_vmem_create', 'parent': 'unix_vmem_alloc', 'value': 250, 'label': 'unix_vmem_create'},
    {'id': 'unix_vmem_destroy', 'parent': 'unix_vmem_alloc', 'value': 120, 'label': 'unix_vmem_destroy'},
    
    {'id': 'unix_page_pp_lock', 'parent': 'unix_page_hashin', 'value': 120, 'label': 'unix_page_pp_lock'},
    {'id': 'unix_page_pp_unlock', 'parent': 'unix_page_hashin', 'value': 60, 'label': 'unix_page_pp_unlock'},
    
    {'id': 'unix_vmem_seg_alloc', 'parent': 'unix_vmem_create', 'value': 150, 'label': 'unix_vmem_seg_alloc'},
    {'id': 'unix_vmem_seg_free', 'parent': 'unix_vmem_create', 'value': 80, 'label': 'unix_vmem_seg_free'},
    
    {'id': 'genunix_pfn_to_page', 'parent': 'genunix_btop', 'value': 120, 'label': 'genunix_pfn_to_page'},
    {'id': 'genunix_page_to_pfn', 'parent': 'genunix_btop', 'value': 60, 'label': 'genunix_page_to_pfn'},
    
    {'id': 'ufs_getblk', 'parent': 'ufs_bread', 'value': 120, 'label': 'ufs_getblk'},
    {'id': 'ufs_bio_read', 'parent': 'ufs_bread', 'value': 50, 'label': 'ufs_bio_read'},
    
    {'id': 'ufs_balloc', 'parent': 'ufs_bwrite', 'value': 100, 'label': 'ufs_balloc'},
    {'id': 'ufs_bio_write', 'parent': 'ufs_bwrite', 'value': 40, 'label': 'ufs_bio_write'},
]

df_unix_calls = pd.DataFrame(unix_calls_data)
df_unix_calls.to_csv('data/unix_system_calls.csv', index=False)
print('Unix system calls data saved to: data/unix_system_calls.csv')