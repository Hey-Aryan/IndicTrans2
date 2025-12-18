#!/bin/bash

# This script evaluates the performance of a machine translation system 
# on a evaluation set in forward direction. For example, if the evaluation set 
# consists of language pairs, such as X-En, where X represents an Indic language 
# and En represents English, then this script evaluates translation from X to En.
#
# Usage: bash eval.sh <devtest_data_dir> <ckpt_dir> <output_dir> [system_name] [lang_filter]
# Example: bash eval.sh eval_data/in22-gen base_checkpoint/indic-en-preprint/fairseq_model eval_results/in22-gen it2_base hin_Deva,ben_Beng

# bash eval.sh eval_data/in22-gen base_checkpoint/indic-en-preprint/fairseq_model eval_results/in22-gen it2_base "hin_Deva,kas_Arab,pan_Guru"
# bash eval.sh eval_data/in22-gen data/ks_pa/model/test_best eval_results/finetune-in22-gen it2_base "hin_Deva,kas_Arab,pan_Guru"
# bash eval.sh eval_data/in22-gen data/ks_pa/model/soham_fintune eval_results/soham/in22-gen it2_base "kas_Arab"


echo `date`
devtest_data_dir=$1         # path to the evaluation directory (should contain only test files)
ckpt_dir=$2                 # path to the checkpoint directory
output_dir=$3               # path to output directory for predictions and scores
system=${4:-"it2"}          # name of the machine translation system
lang_filter=${5:-""}        # optional: comma-separated list of source languages to evaluate (e.g., "hin_Deva,ben_Beng")

# Create output directory if it doesn't exist
mkdir -p $output_dir

echo "Evaluation Setup:"
echo "  Data directory: $devtest_data_dir"
echo "  Checkpoint: $ckpt_dir"
echo "  Output directory: $output_dir"
echo "  System: $system"
if [ -n "$lang_filter" ]; then
    echo "  Language filter: $lang_filter"
fi
echo ""


# get a list of language pairs in the `devtest_data_dir`
pairs=$(ls -d $devtest_data_dir/* | sort)


# iterate over each language pair
for pair in ${pairs[@]}; do
    # extract the source and target languages from the pair name
    pair=$(basename $pair)
    src_lang=$(echo "$pair" | cut -d "-" -f 1)
    tgt_lang=$(echo "$pair" | cut -d "-" -f 2)
    
    # If language filter is specified, check if current src_lang is in the filter list
    if [ -n "$lang_filter" ]; then
        # Convert comma-separated list to array
        IFS=',' read -ra LANG_ARRAY <<< "$lang_filter"
        lang_match=false
        for filter_lang in "${LANG_ARRAY[@]}"; do
            # Trim whitespace
            filter_lang=$(echo "$filter_lang" | xargs)
            if [ "$src_lang" = "$filter_lang" ]; then
                lang_match=true
                break
            fi
        done
        
        # Skip if language not in filter
        if [ "$lang_match" = false ]; then
            continue
        fi
    fi

    src_fname=$devtest_data_dir/$src_lang-$tgt_lang/test.$src_lang
    tgt_fname=$devtest_data_dir/$src_lang-$tgt_lang/test.$tgt_lang

    # Create output subdirectory for this language pair
    pair_output_dir=$output_dir/$src_lang-$tgt_lang
    mkdir -p $pair_output_dir

    # check if the source and target files exists
    if [ -f "$src_fname" ] && [ -f "$tgt_fname" ]; then
        echo "Evaluating $src_lang-$tgt_lang ..."
    else 
        echo "Skipping $src_lang-$tgt_lang ..."
        continue
    fi

    # generate translations if the system name contains "it2"
    if [[ $system == *"it2"* ]]; then
        echo "  Generating Translations"
        pred_file=$pair_output_dir/test.$tgt_lang.pred.$system
        bash joint_translate.sh $src_fname $pred_file $src_lang $tgt_lang $ckpt_dir
    else
        pred_file=$pair_output_dir/test.$tgt_lang.pred.$system
    fi

    # compute automatic string-based metrics if the prediction exists for the system
    if [[ -f "$pred_file" ]]; then
        echo "  Computing Metrics"
        scores_file=$pair_output_dir/${src_lang}_${tgt_lang}_${system}_scores.txt
        bash compute_metrics.sh $pred_file $tgt_fname $tgt_lang > $scores_file
        echo "  Scores saved to: $scores_file"
    fi

    # remove the intermediate files from output directory
    rm -rf $pair_output_dir/test.$tgt_lang.pred.$system.*
    rm -rf $pair_output_dir/*.tok
    # Also clean up any .tok files in the eval_data directory
    rm -rf $devtest_data_dir/$src_lang-$tgt_lang/*.tok

done

echo ""
echo "Evaluation completed!"
echo "Results saved to: $output_dir"
echo `date`
