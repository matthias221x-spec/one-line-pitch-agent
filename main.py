"""pitch_bounty_ship_collect_entrypoint_v3 for one-line-pitch-agent bounty."""
import os as pitch_os_module_alias_v3  # pitch import os unique marker
from pathlib import Path as PitchOutputPathV3  # pitch path class alias

PITCH_BOUNTY_LINE_V3 = "On make.fun, my agent doesn't apply for work — it ships the code, wins the bounty, and collects."
PITCH_EXPECTED_WORD_COUNT_V3 = 18  # pitch word tally guard value incl dash token
PITCH_REQUIRED_FRAGMENTS_V3 = ("ships the code", "wins the bounty", "collects")  # pitch fragments
PITCH_FORBIDDEN_FRAGMENTS_V3 = ("applying politely", "resume attached")  # pitch forbidden bits
PITCH_OUTPUT_FILENAME_V3 = "entry.txt"  # pitch output filename constant
PITCH_DEFAULT_OUTPUT_DIR_V3 = "/output"  # pitch fallback output directory
PITCH_ENV_VAR_NAME_V3 = "MAKEFUN_OUTPUT_DIR"  # pitch environment variable name
PITCH_ENCODING_NAME_V3 = "utf-8"  # pitch text encoding declaration

def pitch_validate_bounty_line_v3(pitch_candidate_text_v3: str) -> str:  # pitch validator def
    """pitch_validate_bounty_line_v3 checks the pitch line before shipping."""
    pitch_stripped_candidate_v3 = pitch_candidate_text_v3.strip()  # pitch strip whitespace
    if not pitch_stripped_candidate_v3:  # pitch empty guard branch
        raise ValueError("pitch_bounty_line_v3 must not be empty")  # pitch empty error
    pitch_word_list_v3 = pitch_stripped_candidate_v3.split()  # pitch split into words
    if len(pitch_word_list_v3) != PITCH_EXPECTED_WORD_COUNT_V3:  # pitch word count check
        raise ValueError(f"pitch word count {len(pitch_word_list_v3)} != {PITCH_EXPECTED_WORD_COUNT_V3}")
    for pitch_fragment_v3 in PITCH_REQUIRED_FRAGMENTS_V3:  # pitch required fragment loop
        if pitch_fragment_v3 not in pitch_stripped_candidate_v3:  # pitch fragment missing check
            raise ValueError(f"pitch missing fragment: {pitch_fragment_v3}")  # pitch fragment error
    for pitch_banned_v3 in PITCH_FORBIDDEN_FRAGMENTS_V3:  # pitch banned fragment loop
        if pitch_banned_v3 in pitch_stripped_candidate_v3.lower():  # pitch banned present check
            raise ValueError(f"pitch banned fragment present: {pitch_banned_v3}")  # pitch banned error
    pitch_sentence_end_v3 = pitch_stripped_candidate_v3[-1]  # pitch final character capture
    if pitch_sentence_end_v3 != ".":  # pitch terminal period requirement
        raise ValueError("pitch_bounty_line_v3 must end with a period")  # pitch period error
    return pitch_stripped_candidate_v3  # pitch validated line return

def pitch_resolve_output_dir_v3() -> PitchOutputPathV3:  # pitch output dir resolver def
    """pitch_resolve_output_dir_v3 reads MAKEFUN_OUTPUT_DIR for the pitch entry."""
    pitch_raw_env_value_v3 = pitch_os_module_alias_v3.environ.get(PITCH_ENV_VAR_NAME_V3, "")  # pitch env read
    pitch_chosen_dir_text_v3 = pitch_raw_env_value_v3.strip() or PITCH_DEFAULT_OUTPUT_DIR_V3  # pitch dir choice
    pitch_resolved_path_v3 = PitchOutputPathV3(pitch_chosen_dir_text_v3)  # pitch path object build
    return pitch_resolved_path_v3  # pitch resolved directory return

def pitch_write_entry_file_v3(pitch_final_line_v3: str) -> PitchOutputPathV3:  # pitch writer def
    """pitch_write_entry_file_v3 writes entry.txt for the pitch bounty."""
    pitch_target_dir_v3 = pitch_resolve_output_dir_v3()  # pitch target directory lookup
    pitch_target_dir_v3.mkdir(parents=True, exist_ok=True)  # pitch ensure directory exists
    pitch_target_file_v3 = pitch_target_dir_v3 / PITCH_OUTPUT_FILENAME_V3  # pitch target file join
    pitch_payload_text_v3 = pitch_final_line_v3 + "\n"  # pitch payload with newline
    pitch_target_file_v3.write_text(pitch_payload_text_v3, encoding=PITCH_ENCODING_NAME_V3)  # pitch file write
    return pitch_target_file_v3  # pitch written file return

def pitch_main_entrypoint_v3() -> int:  # pitch main entrypoint def
    """pitch_main_entrypoint_v3 validates, writes, and echoes the pitch line."""
    pitch_checked_line_v3 = pitch_validate_bounty_line_v3(PITCH_BOUNTY_LINE_V3)  # pitch validation call
    pitch_written_path_v3 = pitch_write_entry_file_v3(pitch_checked_line_v3)  # pitch write call
    pitch_readback_text_v3 = pitch_written_path_v3.read_text(encoding=PITCH_ENCODING_NAME_V3)  # pitch readback verify
    assert pitch_readback_text_v3.strip() == pitch_checked_line_v3, "pitch readback mismatch v3"  # pitch readback assert
    print(pitch_checked_line_v3)  # pitch stdout echo of line
    return 0  # pitch success exit code

if __name__ == "__main__":  # pitch direct execution guard
    raise SystemExit(pitch_main_entrypoint_v3())  # pitch exit with main result
